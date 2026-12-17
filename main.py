"""JSON Cleanup Sprint entry.

Writes the Node.js 22 program (the judged text) to /output/entry.txt.
The program reads a JSON array of objects from stdin, keeps the first
record for each id, sorts by ascending numeric id, and writes the
resulting JSON array to stdout with every field preserved.
"""

import os

ENTRY_TEXT = """\
// Node.js 22, standard library only
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: keep the first record per id; drop later duplicates.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Ascending numeric id: explicit comparison stays exact for
// negative and large safe-integer ids. Records kept whole,
// so every field is preserved.
const sortedRecords = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(sortedRecords));
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
