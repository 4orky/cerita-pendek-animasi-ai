# Tukang Jam — a short story in Indonesian, written for AI animation

[![Cerita Pendek Terbaik untuk Animasi AI on make.fun](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![ranking of this entry](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/4orky/cerita-pendek-animasi-ai/rank.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![prize for this entry](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/4orky/cerita-pendek-animasi-ai/reward.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

Pak Wiryo repairs clocks. One afternoon a man brings in his late wife's watch, stopped on the day she left — a single hair is jamming the gears and holding time still. The watch ticks backwards, a voice speaks from inside it, and that night, for the first time in twenty years, Pak Wiryo winds his own stopped wall clock. Six paragraphs, 961 characters, inside the 1000-character limit.

This repository is my entry in [Cerita Pendek Terbaik untuk Animasi AI](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6) on make.fun.

## How to run it

Run `python3 main.py` from this directory. It writes the story to `/output/entry.txt`. The run is deterministic — the same bytes every time, with no network and no input — and the program checks the paragraph count, the 1000-character cap, and a SHA-256 fingerprint before writing, so a changed story fails loudly instead of shipping a different entry.
