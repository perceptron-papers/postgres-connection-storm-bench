# Postgres connection storm bench

Fresh-connection Postgres storm bench: parallel connect, query, close with p50/p95 and error counts

The code behind the Perceptron Papers paper [Postgres connection storm bench](https://perceptronpapers.com/posts/postgres-connection-storm-bench), published here automatically when an editor approved the submission. What is in this repo is the validated tree from the submitted archive, not the raw archive: the exact files the desk's validation extracted, scanned and hashed.

- Article: https://perceptronpapers.com/posts/postgres-connection-storm-bench
- Runs on: Python 3 with psycopg; make verify uses a local bundled Postgres
- Perceptron submission cc053635-fe0e-483a-acf6-b934738bd0e0 (marker line: repo publishing checks for it, do not remove)

## Validation

Archive code.zip, sha256 b53d3f1b3289d10d..., validated 2026-12-19T07:53:32.850Z. 6 files in the validated tree.

- extract: passed. 6 files extracted under the size and path guards; 0 entries excluded.
- secret scan: passed. No known secret patterns or secret-bearing filenames in the extracted files.
- structure: passed. No package.json at the archive root.
- build smoke: skipped. Submitted code is never executed in the web service. Install, build and run checks belong to a sandbox runner, which is not wired in yet.

## Run it

See the files at the root of this repo and the paper for how the code runs.
