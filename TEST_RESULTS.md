# Test results

Command (twice, separate output dirs):

```
OUTPUT_DIR=/tmp/soup-out1 python3 -P -s main.py
OUTPUT_DIR=/tmp/soup-out2 python3 -P -s main.py
```

Result: both runs exit 0 and write byte-identical `entry.txt`
(sha256 c036416ae6c818d174c5d00bf795c14763197c98ddcc79c55031ca765f15d38c).
Revised for the smaller-bytes tie-break: 108 words / 608 bytes before,
91 words / 530 bytes after, same steps, amounts, times and why-line.

- Words: 91 (limit 120)
- Characters: 528 (gate 1–780), bytes 530 (UTF-8, one em dash)
- Numbered steps with amounts and times: yes (1 litre, 750ml, 300g,
  200g, 10 minutes, 250ml, 2 minutes, 1 tbsp x2, 15 minutes)
- Ends with one "Why:" line: yes
- Brands/links: none
- Deterministic reruns: yes

Output text is exactly the plan quoted in CANDIDATES.md.
