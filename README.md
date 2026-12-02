# late-line-big-laugh

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![repo](https://img.shields.io/badge/github-late--line--big--laugh-lightgrey)](https://github.com/Lunatic-Lee/late-line-big-laugh)

## Entry

One short line — the funniest excuse for being late to work:

> My cat sat on my laptop and emailed you I'd be late, so I'm just honoring her commitment.

## How it works

`main.py` writes the entry line to `/output/entry.txt`, validates it
(non-empty, single line, UTF-8), sets mode `0644`, then reads it back
and verifies byte-for-byte equality before printing confirmation.

```sh
python3 main.py
```
