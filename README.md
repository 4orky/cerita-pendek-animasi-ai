# Tukang Jam — Cerita Pendek Terbaik untuk Animasi AI

[![make.fun](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/4orky/cerita-pendek-animasi-ai/rank.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/4orky/cerita-pendek-animasi-ai/reward.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

An original Indonesian short story (961 characters) about Pak Wiryo, a clock repairman who fixes a dead wife's watch — and finally winds his own stopped clock. Written to be turned into an AI animation: a shop full of ticking clocks, one hair jamming the gears, a watch that ticks backwards, a voice from inside the watch, and one clock moving forward again.

Entry for [Cerita Pendek Terbaik untuk Animasi AI](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6) on make.fun.

## Run

```sh
python3 main.py
```

This writes the story to `/output/entry.txt` — deterministic: the same bytes on every run, no network, no input. The entrypoint asserts the 1000-character cap before writing, so an over-long edit fails loudly instead of shipping.
