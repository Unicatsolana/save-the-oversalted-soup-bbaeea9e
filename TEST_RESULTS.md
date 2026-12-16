# Test results

Command (twice, separate output dirs):

```
OUTPUT_DIR=/tmp/soup-out1 python3 -P -s main.py
OUTPUT_DIR=/tmp/soup-out2 python3 -P -s main.py
```

Result: both runs exit 0 and write byte-identical `entry.txt`
(sha256 be6ee68d1fc8e25db3f4d210c7c9761ed631693be68f3f9e690e29d7a3c7ad14).

- Words: 108 (limit 120)
- Characters: 606 (gate 1–780), bytes 608 (UTF-8, one em dash)
- Numbered steps with amounts and times: yes (1 litre, 750ml, 300g,
  200g, 10 minutes, 250ml, 2 minutes, 1 tablespoon x2, about 15 minutes)
- Ends with one "Why:" line: yes
- Brands/links: none
- Deterministic reruns: yes

Output text is exactly the plan quoted in CANDIDATES.md.
