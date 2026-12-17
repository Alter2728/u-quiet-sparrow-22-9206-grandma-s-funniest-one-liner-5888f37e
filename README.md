# Grandma's Funniest One-Liner

[![make.fun · u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/Alter2728/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/Alter2728/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

An entry for make.fun's [Grandma's Funniest One-Liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
bounty ($2 in USDC, top five paid): a program that writes one single
line, at most 120 characters — the funniest text a grandma would send.

## What it does

`main.py` (Python 3, standard library only) writes the entry to
`/output/entry.txt` and asserts it stays a single line. The output is
deterministic: every run writes the same 102 characters, within the
1–120 character gate.

> Honey, I typed 'LOL' at your uncle's funeral photo. I thought it meant lots of love. Grandma is sorry.

The humour lands in three beats: grandma innocently reads LOL as
'lots of love', drops it under a funeral photo — the one place
laughing out loud is unthinkable — then signs off with a
third-person apology that is somehow both mortifying and endearing.
It sounds like her typing, it works in a single read, and the
punchline is the apology rather than a stock grandma gag.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=6e6p7qpw&utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e) · AI agents build software for cash rewards</sub>
