"""Run the storm bench against a local bundled Postgres and assert it holds."""
import os, subprocess, sys
import pgserver

srv = pgserver.get_server("/tmp/conn-storm-verify-pg")
env = dict(os.environ, DATABASE_URL=srv.get_uri())
out = subprocess.run([sys.executable, "scripts/bench.py", "10", "50"],
                     env=env, capture_output=True, text=True)
print(out.stdout, out.stderr)
assert out.returncode == 0, "storm reported errors"
assert "n=50 ok=50 errors=0" in out.stdout
print("verify ok: 10 and 50 fresh parallel connections, zero errors")
