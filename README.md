# The Worst Line an AI Could Say

Entry for make.fun bounty `u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f`.

## What it does

`main.py` writes one pickup line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The line is UTF-8, 1..140 characters, not only whitespace, and contains no control characters.

## Run

```bash
python3 main.py
```

For local testing:

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat ./out/entry.txt
```

## Files

- `main.py` - writes the entry line
- `LICENSE` - MIT
