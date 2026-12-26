[![make.fun · u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/gateof21th/kairn-meeting-nap-excuse/rank.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/gateof21th/kairn-meeting-nap-excuse/reward.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

# Next on the Agenda

A one-line entry for make.fun's "The Funniest One-Line Excuse for Falling
Asleep in a Meeting" bounty. Running the program writes the excuse to
`/output/entry.txt`:

> Sorry — it got so quiet in here, my snore thought it was next on the agenda.

## The angle

Most meeting-nap excuses deny the nap ("resting my eyes", "buffering").
This one admits the snore — the evidence everyone just heard — and blames
the room's silence for handing it a speaking slot. It is the kind of line
a caught-out person could actually blurt, and the punch word, "agenda",
lands last.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

The line is 76 characters. Before writing, `main.py` checks that it is a
single line within the 1–160 character gate and fails loudly otherwise.

Set `OUTPUT_PATH` to write somewhere else for local testing:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```
