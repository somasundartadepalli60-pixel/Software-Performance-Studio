# Software Performance Studio

Intelligent Software Load and Performance Optimization Simulator.

## Start

Requires Python 3.10 or later. No third-party packages, API keys, or separate database server.

```sh
python app.py
```

Open http://127.0.0.1:8000. Do not open the HTML file directly. SQLite creates experiments.sqlite3 automatically. Run tests with `python -m unittest discover -s tests`.

## Features

Configure steady, burst, ramp and seeded random workloads. Adjust worker capacity, database capacity, cache probability, queue limit and autoscaling. Run experiments, inspect timeline ticks, compare five strategies, export JSON or CSV, and load or delete saved experiments. Recommendations are deterministic rules, not machine learning.

## Model

Each tick receives requests, optionally scales workers, processes requests in FIFO order subject to worker and database budgets, then drops excess queued requests. Cached requests bypass the database. Latency is measured in simulated ticks for completed requests only; pending and dropped requests are reported separately. Worker utilization is modeled processing capacity, not actual CPU usage. Comparisons use the same seed and workload but do not model monetary costs, network latency, or real production performance. Head-of-line blocking is intentionally represented.

## Security and deployment

Localhost-only server; anonymous random bearer session cookies isolate histories, not authenticated accounts. SQL statements use parameters. Request validation, origin checking, strict same-site and HttpOnly cookies, CSP and other headers are included. No production TLS, rate limiting, account login or independent security audit. Do not expose this development server to the internet. Browser verification was blocked by the execution environment. Automated HTTP workflow and JavaScript syntax checks passed.

## LOC and tests

LOC_REPORT.json counts physical lines in Python, HTML, CSS and JS, including blank lines. Generated workload tests are explicitly separated from handwritten application and tests. They are executable regression cases with repeated invariant checks, not independent product features. Repository analyzer counting rules and scores may differ.
