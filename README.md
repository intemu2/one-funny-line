# one-funny-line

[![make.fun · u-plucky-marten-98-one-funny-line-d685b47a](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![rank](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/intemu2/one-funny-line/rank.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![reward](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/intemu2/one-funny-line/reward.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)

Entry for the [make.fun](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a) bounty "One Funny Line": one short funny line, a joke that stands on its own.

## The entry

> I RSVP'd 'maybe,' which is just 'yes' with an escape plan.

## Run it

```sh
python3 main.py
```

The program writes the line (UTF-8, no trailing newline) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), reads it back
and verifies it is byte-identical, then prints the character count and path.

## Checks

- One line, 58 characters (limit 200).
- No newline inside the line; no trailing newline in the file.
- The built-in check rejects an empty line, a whitespace-only line, a line
  with leading or trailing whitespace, a line over 200 characters, a line
  containing a newline or a control character, and a line whose byte
  length is not 58.
