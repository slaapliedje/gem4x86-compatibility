# What runs on gem4x86

Games and programs that somebody has tried on [gem4x86](https://github.com/slaapliedje/gem4x86), a GEM desktop for PCs that runs
programs for DOS, Windows 9x and the Atari ST. The list is [`reports.tsv`](reports.tsv); [`index.html`](index.html) shows it with a search.

A game that isn't listed has not been tried. None of these games comes with gem4x86.

## How to read it

| Column | |
|---|---|
| **tested** | **minimal**: it was started and watched for a minute or so, mostly by a script. That says nothing about the rest of the game. **played**: a person has played it, though hardly ever to the end |
| **machine** | **real** or **emulated**. An emulator doesn't get every detail of the hardware right, interrupts and timing above all: a game can fail in one and work on a real PC, or the other way round |
| **result** | *plays*, *starts* (moving pictures), *text only* (it stopped at a text screen; some only wait for an answer there), *black screen*, *ends*, *crashes* |
| **version** | of gem4x86. "In development" is newer than the last release |

## Telling us about a game

[Open a report](../../issues/new/choose): the game, the PC and what happened. **What doesn't work is just as useful.**
One report is for one game on one PC. Please don't attach games, and don't ask for them.

For several at once, a pull request with new lines in `reports.tsv` is welcome: the columns are separated by tabs, and `python3 check.py` says
whether they are right.
