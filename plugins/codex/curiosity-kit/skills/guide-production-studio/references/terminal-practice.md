# Example (synthetic): create a note without overwriting

A new user practises writing a plain text file safely. Prerequisites: a terminal with a POSIX `sh` and a home folder you can write to. Type `sh` in the terminal, then run each block in order in that same window.

Check where you are:

```sh
cd "$HOME"
echo "cd status: $?"
pwd
```

Expected: `cd status: 0`, then your home path. Any other status: stop and note what you saw.

Make a new practice folder. `mkdir` makes a folder only when the name is free:

```sh
mkdir "$HOME/sh-practice-1"
echo "mkdir status: $?"
```

Expected: `mkdir status: 0`. If it says the folder exists, run the block again with `sh-practice-2`, then `sh-practice-3`, until the status is 0. Any other error: stop and note what you saw. Write down the name that gave status 0. That folder is your practice folder, and it is the only one to enter.

Move into your practice folder, putting its name in place of `sh-practice-1`:

```sh
cd "$HOME/sh-practice-1"
echo "cd status: $?"
pwd
ls -A
```

Expected: `cd status: 0`, a path ending in your folder's name, and nothing from `ls -A`. Anything else: stop and note what you saw.

Create the note. `set -C` tells the shell to refuse an existing file, and common shells create the file with an exclusive open, so nothing is overwritten:

```sh
set -C
printf 'first draft\n' > note.txt
echo "write status: $?"
ls -A
cat note.txt
```

Expected: `write status: 0`, then `note.txt`, then `first draft`. Anything else: stop and note what you saw.

Now see a collision. This tries to write different text to the same name:

```sh
set -C
printf 'second draft\n' > note.txt
echo "write status: $?"
cat note.txt
```

Expected: an error such as "cannot overwrite existing file" or "File exists", a status other than 0, and `first draft` still in the file. Anything else: stop and note what you saw.

Recover by writing to a new name in the same folder:

```sh
set -C
printf 'second draft\n' > note-2.txt
echo "write status: $?"
ls -A
cat note-2.txt
```

Expected: `write status: 0`, a listing with `note-2.txt` and `note.txt`, then `second draft`. If the shell says `note-2.txt` exists, run the block again with `note-3.txt` in both places. Anything else: stop and note what you saw.

If the window closes before a `write status` prints, open a new one and run `sh`. Then work only from the folder you wrote down, the one whose `mkdir` printed status 0. If you have no record of that name, stop. Which folder is yours is then the user's call. Enter it, putting its name in place of `sh-practice-1`:

```sh
cd "$HOME/sh-practice-1"
echo "cd status: $?"
ls -A
```

Expected: `cd status: 0` and a listing with only files these steps made. Anything else: stop and note what you saw.

Name the file the interrupted block was writing. That is `note.txt` for the first create block or the collision, and the `note-2.txt` or `note-3.txt` you chose for the recovery block. First check the listing for every file an earlier block confirmed, such as `note.txt` once the first create block showed `first draft`. If one is missing, stop, note what you saw and run nothing more. Otherwise, if the listing lacks the target and the interrupted block creates it, run that block again. `set -C` keeps this safe because it refuses the file if it does exist. Otherwise read the target, with its name in place of `note.txt`. When the target was a new name, also read `note.txt` as written to check the original:

```sh
cat note.txt
```

Expected: `note.txt` holds exactly `first draft`, and `note-2.txt` or `note-3.txt` holds exactly `second draft`. Anything else, including no text or only part of the line: stop, leave the files as they are and note what you saw. If every file read shows its whole expected line, go on from the block after the interrupted one.

The files and folder stay in place. Removing them is the user's call.
