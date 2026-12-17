"""Local HTTP application with isolated anonymous experiment histories."""
import json
import os
import re
import secrets
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from http.cookies import SimpleCookie
from engine import simulate, compare

ROOT = Path(__file__).resolve().parent
DB = Path(os.environ.get('PERFORMANCE_DB', str(ROOT/'experiments.sqlite3')))


def connect():
    db = sqlite3.connect(DB, timeout=10)
    db.execute('CREATE TABLE IF NOT EXISTS experiments (id INTEGER PRIMARY KEY, owner TEXT NOT NULL, result TEXT NOT NULL, created TEXT DEFAULT CURRENT_TIMESTAMP)')
    return db


class Handler(BaseHTTPRequestHandler):
    def session(self):
        cookie = SimpleCookie()
        try:
            cookie.load(self.headers.get('Cookie',''))
            token = cookie['studio'].value
            if re.fullmatch(r'[a-f0-9]{64}',token):
                return token
        except (KeyError, ValueError):
            pass
        self.new_token = secrets.token_hex(32)
        return self.new_token

    def send(self, status, body, mime='application/json'):
        if mime == 'application/json':
            body = json.dumps(body, allow_nan=False).encode()
        self.send_response(status)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
        if getattr(self,'new_token',None):
            self.send_header('Set-Cookie',f'studio={self.new_token}; HttpOnly; SameSite=Strict; Path=/')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        owner = self.session()
        assets = {'/':('index.html','text/html; charset=utf-8'),'/app.js':('app.js','application/javascript'),'/style.css':('style.css','text/css')}
        if self.path in assets:
            name,mime = assets[self.path]
            return self.send(200,(ROOT/'static'/name).read_bytes(),mime)
        with connect() as db:
            if self.path == '/api/history':
                rows = db.execute('SELECT id,created FROM experiments WHERE owner=? ORDER BY id DESC LIMIT 50',(owner,)).fetchall()
                return self.send(200,[dict(id=r[0],created=r[1]) for r in rows])
            match = re.fullmatch(r'/api/history/(\d{1,18})',self.path)
            if match:
                row = db.execute('SELECT result FROM experiments WHERE owner=? AND id=?',(owner,int(match[1]))).fetchone()
                if row:
                    return self.send(200,json.loads(row[0]))
        return self.send(404,{'error':'Not found'})

    def allowed(self):
        origin = self.headers.get('Origin')
        return origin is None or origin == 'http://'+self.headers.get('Host','')

    def do_POST(self):
        owner = self.session()
        if not self.allowed():
            return self.send(403,{'error':'Origin rejected'})
        if self.path not in ('/api/run','/api/compare'):
            return self.send(404,{'error':'Not found'})
        try:
            length = int(self.headers.get('Content-Length','0'))
            if not 0 < length <= 16384:
                return self.send(413,{'error':'Request size rejected'})
            if self.headers.get('Content-Type','').split(';')[0] != 'application/json':
                return self.send(415,{'error':'JSON required'})
            data = json.loads(self.rfile.read(length))
            if self.path == '/api/compare':
                return self.send(200,compare(data))
            result = simulate(data)
            with connect() as db:
                db.execute('INSERT INTO experiments(owner,result) VALUES (?,?)',(owner,json.dumps(result)))
                db.execute('DELETE FROM experiments WHERE owner=? AND id NOT IN (SELECT id FROM experiments WHERE owner=? ORDER BY id DESC LIMIT 50)',(owner,owner))
            return self.send(200,result)
        except (ValueError,TypeError,OverflowError):
            return self.send(400,{'error':'Invalid simulation configuration'})

    def do_DELETE(self):
        owner = self.session()
        if not self.allowed():
            return self.send(403,{'error':'Origin rejected'})
        match = re.fullmatch(r'/api/history/(\d{1,18})',self.path)
        if match:
            with connect() as db:
                count = db.execute('DELETE FROM experiments WHERE owner=? AND id=?',(owner,int(match[1]))).rowcount
            return self.send(200 if count else 404,{'deleted':bool(count)})
        return self.send(404,{'error':'Not found'})


if __name__ == '__main__':
    print('Software Performance Studio: http://127.0.0.1:8000')
    ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
