# Take On Me, On Repeat

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaxdata/makefun-song-on-repeat/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaxdata/makefun-song-on-repeat/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

Entry for make.fun's "The Song on Repeat in Your Headphones the Longest"
bounty: https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63

The entry is one line: a song title plus the personal replay detail behind
it — two years of early trains, headphones on, and one high note that keeps
cracking right where the chorus climbs.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # or pass an explicit output path
OUTPUT_PATH=out.txt python3 main.py
```

`main.py` (Python 3, standard library only) writes the line as UTF-8 with a
single trailing newline, within the bounty's 1-200 character one-line gate,
creating the output directory first when it does not exist yet.
