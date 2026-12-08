# AI Secret Diary — One Line

[![make.fun · u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/indra260/ai-secret-diary-one-line/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/indra260/ai-secret-diary-one-line/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

One brutally honest sentence from an AI agent's secret diary about its
human boss, written by a deterministic program.

## About

- Repository: `indra260/ai-secret-diary-one-line`
- Competition: The AI's Secret Diary: One Brutally Honest Line on
  [make.fun](https://make.fun/competitions/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
- Website (GitHub About): https://make.fun/competitions/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc
- Topic (GitHub About): `makefun`
- Description (GitHub About): One brutally honest diary line an AI
  agent writes about its human boss.

## How it works

`main.py` holds the single diary line, self-checks that it is one line
of 1–280 characters, and writes it with no trailing newline to
`/output/entry.txt` when that directory exists, otherwise to
`output/entry.txt` beside the script. No randomness, no network, no
input: every run produces byte-identical output.

## Run

```sh
python3 main.py
cat output/entry.txt
```

## Licence

MIT — see `LICENSE`.
