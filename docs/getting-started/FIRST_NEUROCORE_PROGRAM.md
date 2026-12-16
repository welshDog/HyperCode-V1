# Your first HyperCode program with NeuroCore

Make a tiny character printer. Type `A` once and get `AAA`. Then change
one line to choose how many copies it prints. Allow about 30 minutes
for the three experiments. Each has a stopping point you can return to.

Use the NeuroCore instruction set in the [reference interpreter](../../scripts/HYPERCORE_INTERPRETER.py).
The file extension for this lesson is `.hypercore`. The higher-level
`.hc` examples in this repository use different syntax.

## Before you start · 5 minutes

Open a terminal in the repository folder. You should see the `scripts`
and `examples` folders side by side. Check the Python version.

```sh
python --version
```

Use Python 3.10 or newer. If your system uses `python3` or `py`, use that
name in each command below. This lesson needs only the standard library.

Create a plain UTF-8 text file called `repeat.hypercore` in the repository
folder. Keep the terminal open. Each time you edit the file, save it and
run this same command.

```sh
python scripts/HYPERCORE_INTERPRETER.py repeat.hypercore
```

## 1. Read one character · 5 minutes

Imagine a row of boxes called cells. Each holds a number and starts at
zero. The pointer tells you which box the program is using. It starts
at cell 0. Put these two lines in your file.

```text
,   # Read one character into the current cell.
.   # Print the character stored there.
```

Run the command. Type `A` and press Enter. The terminal may show what
you typed on one line, then the program prints a single **A**. The shell
prompt can appear right next to it because the period adds no newline.

Pause here. The comma waits for input. The period uses the stored value
without emptying the cell. Everything after a hash on that line is a
comment, so the computer ignores the explanation.

## 2. Reuse the value · 5 minutes

Replace the file with these four lines. Save and run it again.

```text
,
.
.
.
```

Type `B` and press Enter. Expect **BBB**. Only the first line reads
anything. Try replacing the last period with a plus sign followed by a
period. The plus adds one to the number in the cell. With input `B`,
the final character becomes `C`, so you should get **BBC**.

## 3. Give the printer a counter · 10 minutes

A row of periods is easy to count up to three. For a longer run, use
another cell to keep track of how many copies remain. Replace the file
once more.

```text
,       # Cell 0 stores the character.
>+++    # Move right to cell 1 and set its value to 3.
[
    <.  # Move left and print the character.
    >-  # Return right and subtract one from the counter.
]
```

Try `A` again. The opening bracket skips the loop when the current cell
is zero. The closing bracket repeats the body while that cell still
has a value. Both checks happen on cell 1.

| After this many trips | Cell 0 | Cell 1 | Output so far |
| ---: | --- | ---: | --- |
| 0 | A | 3 | empty |
| 1 | A | 2 | A |
| 2 | A | 1 | AA |
| 3 | A | 0 | AAA |

## Check your understanding · 5 minutes

Change `>+++` to `>+++++`. Type `Z` and expect **ZZZZZ**. Then remove
all five plus signs but leave the arrow. Type `Z` again. The counter
starts at zero, so this time the program prints nothing.

If the printer keeps going, press Ctrl+C. Check that the line before
the closing bracket moves right and subtracts one. If you see a file
error, check whether the editor added a hidden `.txt` extension.

For a next exercise, keep the counter and replace the input character
with a number you build yourself. Follow the [two-cell letter trace](../HYPERCORE_EXAMPLES.md)
and predict what the period will print before you run it.
