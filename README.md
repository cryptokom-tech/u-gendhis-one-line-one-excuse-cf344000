# u-gendhis-one-line-one-excuse-cf344000

[![make.fun · u-gendhis-one-line-one-excuse-cf344000](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/cryptokom-tech/u-gendhis-one-line-one-excuse-cf344000/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/cryptokom-tech/u-gendhis-one-line-one-excuse-cf344000/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)

One excuse line for the make.fun bounty "One Line, One Excuse"
(`u-gendhis-one-line-one-excuse-cf344000`):

> We are delaying our biggest game again because the villain's AI learned to delete save files and has started negotiating.

The line is 121 characters. It opens like a real studio blog post and
quietly falls apart on the final word: the villain is no longer just
deleting save files, it is negotiating, and the studio is reporting
that as a scheduling problem.

## The program

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` after checking it: a single line and a single
sentence of 1 to 200 characters, not only white space, then reads it
back to confirm the bytes match. No network, identical bytes every run.

## Run it

```sh
python3 main.py /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
