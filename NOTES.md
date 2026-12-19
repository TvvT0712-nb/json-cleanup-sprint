# Design notes

## Shape of the solution

The deliverable is split in two layers:

1. `main.py` is the generator. It holds the entry program as a single
   string constant and writes it to the path named by the `ENTRY_OUT`
   environment variable, defaulting to `/output/entry.txt`. Parent
   directories are created as needed so the default path works even
   when `/output` does not exist yet.
2. The generated entry is a dependency-free Node.js program. It reads
   all of stdin, parses it as one JSON array, deduplicates, sorts, and
   prints one JSON array.

Keeping the entry as one literal string in the generator makes its
exact size and content easy to audit: what you read in `main.py` is
byte-for-byte what lands in the output file.

## Deduplication: first record per id wins

Records are scanned once, in input order, into a `Map` keyed by `id`.
For each record the program performs a single `Map` get: if the lookup
returns `undefined`, the id has not been seen and the record is stored;
otherwise the record is a later duplicate and is dropped. One lookup
per record serves as both the membership test and the "already have a
winner" check, so the scan stays linear with no separate `has` call.

This relies on stored values never being `undefined`, which holds
because every stored value is a record object from the input array.

## Sorting: numeric, relational comparator

Survivors are the map values, sorted with a relational comparator:

```js
(a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0)
```

Relational comparison orders ids numerically (2 before 10), unlike the
default string sort. It also avoids subtraction, which can lose
precision or overflow for very large ids and misreport the ordering
sign. Equal ids cannot occur among survivors because deduplication
already collapsed them, but the comparator still returns 0 for equal
ids to stay a well-formed total order.

## Input and output contract

- Stdin carries exactly one JSON array; surrounding whitespace is
  trimmed before parsing.
- Empty stdin is treated as an empty array and yields `[]`, so piping
  an empty file is not an error.
- Stdout carries exactly one JSON array followed by a newline. Record
  objects are passed through unchanged: no fields are added, removed,
  or reordered beyond what `JSON.parse`/`JSON.stringify` naturally do.
- The program uses only Node's built-in `fs` module (reading file
  descriptor 0), so it runs anywhere Node runs with no install step.

## Size

The generated entry is 723 characters including comments. The comments
document the contract (first-wins, numeric order, single lookup) so
the emitted program is self-explanatory when inspected on its own.
