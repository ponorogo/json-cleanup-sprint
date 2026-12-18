[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ponorogo/json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ponorogo/json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint: One Program, Perfect Output

Entry for the make.fun bounty. `main.py` (standard library only,
deterministic) writes the judged text — a Node.js 22 program of at most
1,000 characters — to `/output/entry.txt`, or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set.

## The program

```js
// JSON Cleanup — Node.js 22, standard library only.
// First record per id wins; sort by ascending numeric id.
const fs = require("node:fs");

// Strip a BOM JSON.parse rejects (first char only).
const input = fs.readFileSync(0, "utf8");
const records = JSON.parse(input[0] === "\uFEFF" ? input.slice(1) : input);

// One pass: keep first record per id untouched (all fields and
// field order preserved); drop later duplicates.
const seenIds = new Set();
const survivors = [];
let lastId = -Infinity;
let ascending = true;
for (const record of records) {
  const id = record.id;
  if (seenIds.has(id)) continue;
  seenIds.add(id);
  if (id < lastId) ascending = false;
  lastId = id;
  survivors.push(record);
}

// Direct comparison (not strings/subtraction) orders negatives and
// large safe integers exactly; skip sort if already ascending.
if (!ascending) {
  survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
}
process.stdout.write(JSON.stringify(survivors) + "\n");
```

## Why it is correct and efficient

- **First wins:** one pass with a `Set` of ids already kept (each
  record's `id` is read once into a local); the first
  record for an id is pushed untouched, so every field and the original
  field order are preserved exactly, and later duplicates — whatever
  different data they carry — are dropped.
- **Exact numeric order:** ids are compared directly (`<` / `>`), never
  as strings and never by subtraction, so negatives and large safe
  integers near `Number.MAX_SAFE_INTEGER` order exactly.
- **No needless work:** the pass also notes whether survivors already
  emerge in ascending id order; if so the sort is skipped entirely.
  Otherwise a single in-place sort finishes the job — O(n) average
  dedupe plus O(n log n) worst-case sort, nothing quadratic.
- **Output discipline:** standard library only, reads stdin once
  (a leading BOM, which `JSON.parse` would reject, is stripped by
  checking only the first character, never scanning the input),
  writes exactly the resulting JSON array plus a newline to stdout.
  An empty input array yields `[]`.

Verified with Node against duplicate ids, negative ids, an empty
array, extra/nested fields with field order, already-ascending input,
safe-integer extremes, BOM-prefixed input, and a 200,000-record input.
