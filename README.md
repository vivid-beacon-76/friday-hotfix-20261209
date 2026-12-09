# Friday 5 PM Hotfix: the sharpest one-line commit message

Entry for the make.fun competition
`u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1`.

## What it does

`main.py` writes exactly one line to `/output/entry.txt`: the git commit
message for a Friday 5 PM production hotfix. The line names what broke and
that it is fixed, in as few hard words as possible, with the wit drawn from
the hour itself:

> fix: 16:58 deploy double-charged 412 checkouts; refunded, reverted, weekend saved

81 characters, one line, no trailing newline issues: the file holds exactly
the line above.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See `LICENSE`.
