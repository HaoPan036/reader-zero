# First Line

This is a little script that takes the first nonblank line of a note as its title.

I wanted a title for every note. For a while I had fourteen notes called Tuesday.

The script keeps your words. A date above the title wins, even when the next line would make a better title. It stops reading at the first nonblank line, so it never sees that better line.

## Try it

From the directory containing `first.py`, use Python 3 and a POSIX shell.

```sh
printf '\n  Tuesday  \nWhat the heron ate\n' | python3 first.py
```

It prints `Tuesday`. It strips leading and trailing whitespace and leaves the whitespace between words alone.

To try it on your own note, replace `note.txt` with your file's path.

```sh
python3 first.py < note.txt
```

The script reads standard input, prints to standard output and never edits the file. An all-blank note produces no output at all.
