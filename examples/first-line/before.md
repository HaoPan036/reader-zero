# First Line

This little script prints the first nonblank line of a note as its title.

I wanted a title for every note. For a while I had fourteen notes called Tuesday.

## Try it

From the directory containing `first.py`, use Python 3 and a POSIX shell.

```sh
printf '\n  Tuesday  \nWhat the heron ate\n' | python3 first.py
```

It prints `Tuesday` and stops reading. A date above the title wins, even when the next line would make a better title.

The script trims leading and trailing whitespace. It leaves the whitespace between words alone. An all-blank note produces no output.

To try your own note, replace `note.txt` with its path.

```sh
python3 first.py < note.txt
```

The script reads standard input, prints to standard output and never edits your file.
