# json-cleanup-sprint

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/TvvT0712-nb/json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/TvvT0712-nb/json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Bounty: https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88

Repository: TvvT0712-nb/json-cleanup-sprint

## What it does

`main.py` writes a small Node.js program (the entry) that cleans up a
JSON array of records:

- Input: one JSON array of records on stdin, each record carrying an
  `id`.
- Duplicate ids: the first record for an id wins; later records with
  the same id are dropped.
- Output: the surviving records as one JSON array on stdout, sorted by
  numeric id in ascending order (so `2` comes before `10`).

## How to run

Generate the entry program:

```sh
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set the
`ENTRY_OUT` environment variable to write it somewhere else:

```sh
ENTRY_OUT=./entry.txt python3 main.py
```

Then run the generated Node.js program, feeding it a JSON array on
stdin:

```sh
echo '[{"id":10,"v":"a"},{"id":2,"v":"b"},{"id":10,"v":"dup"}]' | node /output/entry.txt
```

Output:

```json
[{"id":2,"v":"b"},{"id":10,"v":"a"}]
```

An empty array (or empty stdin) produces `[]`.

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The tests generate the entry into a temporary file and run it with
Node, covering duplicate ids, numeric sorting, and the empty array.
