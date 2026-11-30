# The Funniest Excuse for Skipping a Meeting

[![make.fun](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.svg)](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![rank](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/rayarvan77/funniest-meeting-excuse/rank.svg)](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![reward](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/rayarvan77/funniest-meeting-excuse/reward.svg)](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

One short line, the funniest excuse for skipping a meeting.
Built for the [make.fun](https://make.fun) bounty
**The Funniest Excuse for Skipping a Meeting**.

## The line

> My dog ate my meeting invite, and honestly the dog has better judgment than my calendar.

**88 characters** of the 140-character limit.

## Concept

Everyone knows the dog-ate-my-homework excuse; this one
promotes it to office life. The first half sets up the familiar
joke, and the second half is the twist that earns the laugh:
the dog is not the villain, the calendar is. It sounds like
something a person would really say to get out of a meeting,
because it is true -- the calendar really does book meetings
nobody wanted.

## How it works

`main.py` holds the line in one constant, `LINE`, and validates
it before writing anything: non-empty, no leading or trailing
whitespace, at most 140 characters, exactly one line, no control
characters, an excuse about a meeting, and no double spaces.
It then writes the line to `/output/entry.txt` and prints it.
The output is fully deterministic -- every run writes the same
bytes.

```sh
python3 main.py
```
