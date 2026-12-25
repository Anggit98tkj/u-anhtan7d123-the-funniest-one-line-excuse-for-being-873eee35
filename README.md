# The Funniest One-Line Excuse for Being Late to Work

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/Anggit98tkj/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/Anggit98tkj/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)

Bounty page: https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35

A tiny Python program that writes one punchy, original one-line excuse
for being late to work. The line is built to be blurted out at the
boss's desk in a single breath: three alarms should have been plenty,
so their failure is reframed as organised labour action, and the
demand for weekends off lands the joke.

## Run

```sh
python3 main.py
```

This writes the excuse to `/output/entry.txt` when that directory is
available and writable, and otherwise to a local `output/entry.txt`.
The program validates that the entry is a single non-blank line of at
most 140 characters, writes it atomically, and reads it back to verify
the bytes on disk before reporting the character count.
