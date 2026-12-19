"""Connection fan-out bench: fresh-connection storms against any Postgres.

Usage: DATABASE_URL=postgres://... python scripts/bench.py [n ...]
Each worker opens a brand new connection, runs one small query, closes.
No pool, no reuse: this is what a fleet of short-lived agents does.
"""
import os, sys, time, math
from concurrent.futures import ThreadPoolExecutor
import psycopg

DSN = os.environ["DATABASE_URL"]

def pct(xs, p):
    xs = sorted(xs)
    return round(xs[max(0, math.ceil(p / 100 * len(xs)) - 1)], 1)

def one(_):
    t0 = time.perf_counter()
    try:
        with psycopg.connect(DSN, connect_timeout=15) as c:
            t1 = time.perf_counter()
            pid = c.execute("select pg_backend_pid()").fetchone()[0]
            t2 = time.perf_counter()
        return True, (t1 - t0) * 1000, (t2 - t0) * 1000, pid, ""
    except Exception as e:
        return False, 0, (time.perf_counter() - t0) * 1000, None, str(e)[:160]

def storm(n):
    t0 = time.perf_counter()
    with ThreadPoolExecutor(max_workers=n) as ex:
        results = list(ex.map(one, range(n)))
    ok = [r for r in results if r[0]]
    err = [r for r in results if not r[0]]
    print(f"n={n} ok={len(ok)} errors={len(err)} "
          f"distinct_backend_pids={len({r[3] for r in ok})} "
          f"wall_s={time.perf_counter() - t0:.2f} "
          f"connect_ms p50={pct([r[1] for r in ok], 50)} p95={pct([r[1] for r in ok], 95)} "
          f"connect+query_ms p50={pct([r[2] for r in ok], 50)} p95={pct([r[2] for r in ok], 95)}")
    for r in err[:5]:
        print("  error:", r[4])
    return len(err)

if __name__ == "__main__":
    sizes = [int(a) for a in sys.argv[1:]] or [10, 50, 100]
    raise SystemExit(1 if sum(storm(n) for n in sizes) else 0)
