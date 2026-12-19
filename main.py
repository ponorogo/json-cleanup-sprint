"""JSON Cleanup Sprint — make.fun entry (revision 19 Dec).

Writes a Node.js 22 program (the judged text, at most 1,000 characters)
to /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set.
Standard library only, deterministic.
"""

import os

TEXT = """// JSON Cleanup — Node.js 22, stdlib only. First record per
// id wins; survivors sort by ascending numeric id.
const fs = require("node:fs");

// Read stdin once; drop a BOM JSON.parse would reject.
const text = fs.readFileSync(0, "utf8");
const records = JSON.parse(text.charCodeAt(0) === 0xfeff ? text.slice(1) : text);

// One pass, one Set lookup per record: add() grows the set
// only for a new id (-0 = 0), so unchanged size = duplicate.
// First records stay untouched, every field in order.
const seen = new Set();
const kept = [];
for (const record of records) {
  const before = seen.size;
  seen.add(record.id);
  if (seen.size !== before) kept.push(record);
}

// Direct comparison, never strings or subtraction: negatives
// and large safe integers order exactly. TimSort is linear on
// sorted runs, so no ascending-tracking flag is needed.
kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
process.stdout.write(JSON.stringify(kept) + "\\n");
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
