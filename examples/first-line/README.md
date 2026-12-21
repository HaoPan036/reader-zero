# First Line

This is a little script that takes the first nonblank line of a note as its title. What it does is find the first line that isn't blank. That's the title it gives you.

I wanted a title for every note. For a while I had fourteen notes called Tuesday.

The script keeps your words. A date above the title wins, even when the next line would make a better title. It stops reading at the first nonblank line, so it never sees that better line. This is how it works in terms of how it operates.

## Try it

From the directory containing `first.py`, use Python 3 and a POSIX shell. The following example is an example of how to get started.

```sh
printf '\n  Tuesday  \nWhat the heron ate\n' | python3 first.py
```

The output is the following output: `Tuesday`. It strips leading and trailing whitespace. It leaves the whitespace between words alone. This means the spaces between words are preserved.

To run it on your own file, use the following command to run it on your file.

```sh
python3 first.py < note.txt
```

Replace `note.txt` with your file's path. The script reads standard input, prints to standard output and never edits the file. An all-blank note produces no output at all. There will be no output if the note contains only blank lines.
