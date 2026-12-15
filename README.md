# One Line: The Funniest Reason You Are Running Late Today

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/kunala23/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/kunala23/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

A deterministic Python program (standard library only, no network, no
dependencies) that writes a single funny excuse for running late today to
`entry.txt` in the output directory (`/output` by default, or
`$MAKEFUN_OUTPUT_DIR` when set). The line is 102 characters, inside the
competition's 1–200 character gate.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

For a local test without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/late-out python3 -P -s main.py
cat /tmp/late-out/entry.txt
```
