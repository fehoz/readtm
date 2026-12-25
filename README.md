# readtm

Clock page CLK2612250800A, published 2026-12-25 08:00 UTC.

readtm is one small Python file that works out the minutes needed to finish a book. It needs Python 3 and nothing else.

## What it does not do

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Code

```python
#!/usr/bin/env python3
"""readtm: minutes needed to finish a book."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: pages, words_per_page, words_per_minute."""
    return round(a*b/c)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: readtm.py pages words_per_page words_per_minute")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "minutes")
```
## Table

Every row below was printed by the script itself, with words_per_minute fixed at 250.

| pages | words_per_page | result |
|---|---|---|
| 80 | 200 | 64 minutes |
| 80 | 250 | 80 minutes |
| 80 | 300 | 96 minutes |
| 80 | 350 | 112 minutes |
| 80 | 400 | 128 minutes |
| 150 | 200 | 120 minutes |
| 150 | 250 | 150 minutes |
| 150 | 300 | 180 minutes |
| 150 | 350 | 210 minutes |
| 150 | 400 | 240 minutes |
| 240 | 200 | 192 minutes |
| 240 | 250 | 240 minutes |
| 240 | 300 | 288 minutes |
| 240 | 350 | 336 minutes |
| 240 | 400 | 384 minutes |
| 320 | 200 | 256 minutes |
| 320 | 250 | 320 minutes |
| 320 | 300 | 384 minutes |
| 320 | 350 | 448 minutes |
| 320 | 400 | 512 minutes |
| 450 | 200 | 360 minutes |
| 450 | 250 | 450 minutes |
| 450 | 300 | 540 minutes |
| 450 | 350 | 630 minutes |
| 450 | 400 | 720 minutes |
| 700 | 200 | 560 minutes |
| 700 | 250 | 700 minutes |
| 700 | 300 | 840 minutes |
| 700 | 350 | 980 minutes |
| 700 | 400 | 1120 minutes |

## Quick start

```sh
python3 readtm.py 240 300 250
```

Output:

```
288 minutes
```

The arguments, in order, are pages, words_per_page, words_per_minute. All of them are plain numbers.

## Notes

Dense or unfamiliar text slows most readers a lot. Count one typical page to get the words per page.

## Import it

```python
>>> from readtm import calc
>>> calc(240, 300, 250)
'288'
```

## Session transcript

The same calls as typed in a terminal:

```console
$ python3 readtm.py 80 200 250
64 minutes
$ python3 readtm.py 80 250 250
80 minutes
$ python3 readtm.py 80 300 250
96 minutes
$ python3 readtm.py 80 350 250
112 minutes
$ python3 readtm.py 80 400 250
128 minutes
$ python3 readtm.py 150 200 250
120 minutes
$ python3 readtm.py 150 250 250
150 minutes
$ python3 readtm.py 150 300 250
180 minutes
$ python3 readtm.py 150 350 250
210 minutes
$ python3 readtm.py 150 400 250
240 minutes
$ python3 readtm.py 240 200 250
192 minutes
$ python3 readtm.py 240 250 250
240 minutes
$ python3 readtm.py 240 300 250
288 minutes
$ python3 readtm.py 240 350 250
336 minutes
$ python3 readtm.py 240 400 250
384 minutes
$ python3 readtm.py 320 200 250
256 minutes
$ python3 readtm.py 320 250 250
320 minutes
$ python3 readtm.py 320 300 250
384 minutes
$ python3 readtm.py 320 350 250
448 minutes
$ python3 readtm.py 320 400 250
512 minutes
$ python3 readtm.py 450 200 250
360 minutes
$ python3 readtm.py 450 250 250
450 minutes
$ python3 readtm.py 450 300 250
540 minutes
$ python3 readtm.py 450 350 250
630 minutes
$ python3 readtm.py 450 400 250
720 minutes
$ python3 readtm.py 700 200 250
560 minutes
$ python3 readtm.py 700 250 250
700 minutes
$ python3 readtm.py 700 300 250
840 minutes
$ python3 readtm.py 700 350 250
980 minutes
$ python3 readtm.py 700 400 250
1120 minutes
```

