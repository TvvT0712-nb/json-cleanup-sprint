#!/usr/bin/env python3
"""Write the json-cleanup Node.js entry program to the output path.

Running this file emits a small, dependency-free Node.js program. The
emitted program reads one JSON array of records from stdin, keeps the
first record seen for each id, sorts the surviving records by numeric
id in ascending order, and writes the result as a JSON array to stdout.

The output path comes from the ENTRY_OUT environment variable and
defaults to /output/entry.txt.
"""

ENTRY = r"""// json-cleanup: first record per id wins, sorted by numeric id.
// Input: one JSON array on stdin. Output: one JSON array on stdout.
// Later duplicates are dropped; 2 sorts before 10 (numeric order).
// One Map get per record tests whether its id is already known.
// Empty stdin gives an empty list.
const fs = require("fs");
const text = fs.readFileSync(0, "utf8").trim();
const records = text ? JSON.parse(text) : [];
const byId = new Map();
for (const record of records) {
  if (byId.get(record.id) === undefined) {
    byId.set(record.id, record);
  }
}
const survivors = [...byId.values()];
survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
process.stdout.write(JSON.stringify(survivors) + "\n");
"""

import os
from pathlib import Path

DEFAULT_OUTPUT = "/output/entry.txt"


def output_path():
    """Return where the entry program should be written.

    ENTRY_OUT wins when set and non-empty; otherwise the entry goes to
    the default /output/entry.txt location.
    """
    return Path(os.environ.get("ENTRY_OUT") or DEFAULT_OUTPUT)


def main():
    """Write the entry program, creating parent directories if needed."""
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
