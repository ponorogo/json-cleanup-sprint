"""JSON Cleanup Sprint — make.fun entry.

Writes a Node.js 22 program (the judged text, at most 1,000 characters)
to /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set.
Standard library only, deterministic.
"""

import os

TEXT = """// JSON Cleanup — Node.js 22, standard library only.
// First record per id wins; sort by ascending numeric id.
const fs = require("node:fs");

// Strip a BOM JSON.parse rejects (first char only).
const input = fs.readFileSync(0, "utf8");
const records = JSON.parse(input[0] === "\\uFEFF" ? input.slice(1) : input);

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
process.stdout.write(JSON.stringify(survivors) + "\\n");
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
