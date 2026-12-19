import os

PROGRAM = """// First record per id wins; survivors sorted by numeric id,
// printed as one JSON array. [] -> [].
const fs = require("node:fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass, one lookup each: values are objects, never
// undefined, so get() separates first sight from duplicates.
// First records stay untouched; Map keys stay numeric.
const firstById = new Map();
for (const record of records) {
  if (firstById.get(record.id) === undefined) {
    firstById.set(record.id, record);
  }
}

// Relational comparator: no arithmetic on extreme ids.
const survivors = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);
process.stdout.write(JSON.stringify(survivors));
"""


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
