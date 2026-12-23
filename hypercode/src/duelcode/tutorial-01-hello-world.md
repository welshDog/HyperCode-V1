# HyperCode Tutorial: Your First Program - Hello World 🌟

## 🎯 Learning Objectives

By the end of this tutorial, you will:

- ✅ Understand how HyperCode operations work
- ✅ Learn how to output text to the screen
- ✅ Know the difference between code and output
- ✅ Master basic memory cell manipulation
- ✅ Create your first working HyperCode program

---

## 📋 Before You Start (Checklist)

- [ ] Python 3.10+ installed
- [ ] HyperCode repository cloned
- [ ] Terminal open in an empty practice folder

**Stuck?** Check [INSTALL.md](../../docs/INSTALL.md) for setup help.

---

## Part 1: Understanding Output 💬

### 🧠 Concept: What is Output?

**Output** = Your program **talking to you**. When code runs, it can print messages,
numbers, or results back to you.

### 📊 Visual Representation

```ascii
│  YOUR HYPERCODE PROGRAM                 │
│                                         │
│  ┌──────────────────────────────────┐  │
│  │ Code:                            │  │
│  │ .                                │  │
│  │ (cell holds 72)                  │  │
│  └──────────────────────────────────┘  │
│            ↓ (execution)                │
│  ┌──────────────────────────────────┐  │
│  │ Output (on screen):              │  │
│  │ H                                │  │
│  └──────────────────────────────────┘  │
└─────────────────────────────────────────┘
```

**Key idea**: Your code sends a message → HyperCode receives it → It prints to your
screen.

### 📝 Text Explanation

In most programming languages, you'd write complex print commands. In **HyperCode**, we
keep it **super minimal**:

- `.` means **"print this character"**
- But first, you need to put a character into memory
- Then you print it

Think of it like:

1. Write a letter (put a character in memory)
2. Put it in an envelope (store it)
3. Mail it (print it)

---

## Part 2: Let's Code! 💻

### Step 1: Prepare the reference interpreter

Open the [HyperCore reference interpreter](../../../scripts/HYPERCORE_INTERPRETER.py).
The file includes prose. Copy only the first Python code block into `hypercore.py`
in your practice folder. Save and run the examples in that folder.

**Side-by-Side View:**

| Code Block   | Explanation                                              |
| ------------ | -------------------------------------------------------- |
| `++++++++`   | Increment the cell 8 times → It now holds 8              |
| `++++++++++` | Increment 10 more times → Now it holds 18                |
| `++++++++++` | Increment 10 more times → Now it holds 28                |
| `++++++++++` | Increment 10 more times → Now it holds 38                |
| `++++++++++` | Increment 10 more times → Now it holds 48                |
| `++++++`     | Increment 6 more times → Now it holds 54                 |
| `.`          | **PRINT** the character with ASCII value 54 → prints "6" |

**Visualization:**

```text
┌───┬───┬───┬───┬───┬───┬───┐
│54 │ 0 │ 0 │ 0 │ 0 │ 0 │ 0 │  ← Current value: 54 (ASCII for '6')
└───┴───┴───┴───┴───┴───┴───┘
  ↑
  Pointer here
  ↓
  OUTPUT: "6"
```

**Interactive Demo:**

```hypercode
# Let's count to 54 to print "6"
++++++++++++++++++++++++++++++++++++++++++++++++++++++
.
```

### Step 2: Write your program

Save this code in `hello.hc`:

```hypercode
# HyperCode: Hello World (simplified version)
# Goal: Print the character "H" (ASCII 72)

# Step 1: Set cell to 72
++++++++++  # 10
++++++++++  # 20
++++++++++  # 30
++++++++++  # 40
++++++++++  # 50
++++++++++  # 60
++++++++++  # 70
++          # 72 ← ASCII value for 'H'

# Step 2: Print it!
.
```

### Step 3: Run Your Program

**In the terminal:**

```bash
python -X utf8 hypercore.py hello.hc
```

**Expected output:**

```text
H
```

🎉 **YOU DID IT!** Your program printed "H"!

---

## Part 3: What Just Happened? 🤔

### Memory Model (Visual + Text)

```text
┌──────────────────────────┐
│ Memory Cell [0]:         │
│ Value: 0                 │
└──────────────────────────┘

AFTER all the '+' operations:
┌──────────────────────────┐
│ Memory Cell [0]:         │
│ Value: 72                │
│ (ASCII for 'H')          │
└──────────────────────────┘

AFTER '.':
┌──────────────────────────┐
│ Output to Screen:        │
│ "H"                      │
└──────────────────────────┘
```

### Step-by-Step Breakdown

| Operation  | Effect         | Memory Value   |
| ---------- | -------------- | -------------- |
| `+` (1st)  | Increment      | 1              |
| `+` (2nd)  | Increment      | 2              |
| `...`      | ...            | ...            |
| `+` (72nd) | Increment      | 72             |
| `.`        | Print ASCII 72 | Outputs: **H** |

### ASCII Magic 🪄

**ASCII** (American Standard Code for Information Interchange) maps numbers to
characters:

- 65 = 'A'
- 72 = 'H'
- 33 = '!'

So when you increment to 72 and print, HyperCode converts 72 → 'H' and displays it!

---

## Part 4: Challenge Time! 🎯

### Challenge 1: Print HI (Medium ⭐⭐)

**Goal**: Modify the code to print "HI" instead of just "H"

**Hint**: After printing 'H' (72), you need to:

1. Move to the next cell: `>`
2. Use `+` 73 times to set the cell to 73 (ASCII for 'I').
3. Print it: `.`

**Try it yourself first!** Then check the solution below.

<details>
<summary>💡 Solution (Click to reveal)</summary>

```hypercode
# Print "HI"

# Set cell 0 to 72 ('H')
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++
.

# Move to cell 1
>

# Set cell 1 to 73 ('I')
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
+++
.
```

Save the solution in `hi.hc` and run it in the same folder.

```bash
python -X utf8 hypercore.py hi.hc
```

**Output:**

```text
HI
```

</details>

### Challenge 2: Print a Sentence (Hard ⭐⭐⭐)

**Goal**: Print "HI!" using what you learned

**Hint**:

- 'H' = 72
- 'I' = 73
- '!' = 33

Try building this yourself using three cells!

---

## Part 5: Key Takeaways 🎓

### What You Learned

| Concept        | HyperCode Operation | Example                    |
| -------------- | ------------------- | -------------------------- |
| **Increment**  | `+`                 | `++++` increments by 4     |
| **Move Right** | `>`                 | `>` moves to the next cell |
| **Move Left**  | `<`                 | `<` moves one cell left    |
| **Print**      | `.`                 | `.` prints the character   |
| **Comment**    | `#`                 | `# This is a comment`      |

### Why This Matters

- HyperCode keeps code **minimal** (only 8 core operations!)
- No syntax clutter = **less cognitive load**
- Visual memory model = **easier to understand**
- Direct cause-effect = **satisfying feedback loop**

---

## Part 6: Common Mistakes 🚨

### ❌ Mistake 1: Forgetting to set the value first

```hypercode
# A zero cell emits NUL
.
```

**Why**: A cell starts at 0. Printing that value emits the invisible NUL character.

### ✅ Fix: Always increment first

```hypercode
# Set the cell to 65 ('A') and print it
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
+++++
.
```

---

### ❌ Mistake 2: Not moving cells before setting new values

```hypercode
# Set cell 0 to 72 ('H')
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++
.           # Prints 'H'

++++++++++  # Increments cell 0 again!
+++
.           # Prints 'U' (85)
```

**Why**: Adding 13 to cell 0 changes 72 to 85, so you get `HU`. Move right with `>` before setting up the second letter.

### ✅ Fix: Move before setting the next cell

```hypercode
# RIGHT
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++
.           # Prints 'H'

>           # MOVE to cell 1!

++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
++++++++++
+++
.           # Prints 'I'
```

---

## Part 7: Next Steps 🚀

### Ready to Level Up?

Try printing `HI!` again. Before you run it, predict the value of each cell
and where the pointer will end up.

---

## 📞 Stuck? Questions?

- **Discord**: Ask in #help-beginners
- **GitHub Issues**: Open an issue and mention the tutorial
- **Email**: hello@hypercode.dev

---

## ♿ Accessibility Notes

**This page uses:**

- ✅ **Dual Coding**: Visuals + text side-by-side
- ✅ **Clear Spacing**: Ample white space, no clutter
- ✅ **Sans-serif Fonts**: Arial, better for dyslexic readers
- ✅ **Color Coding**: Code blocks, text blocks visually distinct
- ✅ **Short Modules**: 10-min chunks, not overwhelming
- ✅ **Multiple Entry Points**: Visual, text, interactive, challenge
- ✅ **Progress Tracking**: Clear checkpoints
- ✅ **Dark Mode Ready**: Works in light + dark theme
- ✅ **Large Fonts**: Customizable with Ctrl/Cmd + scroll
- ✅ **No Flashing**: Safe for photosensitive users

---

**Created**: November 11, 2025 **Audience**: Absolute beginners (all neurotypes)
**Neurodivergent-Optimized**: ✅ YES

---

## 🎉 Congratulations!

You've completed HyperCode Tutorial Part 1: Hello World! 🎊

**Progress:**

- ✅ Understood how output works
- ✅ Wrote your first program
- ✅ Ran it successfully
- ✅ Learned to move the pointer between cells
- ⏭️ Ready for variables and memory!

**Next Tutorial**: [Tutorial 02: Variables & Memory](tutorial-02-variables.md)

---

## 🎉 Conclusion

Congratulations! You've successfully:

- Created your first HyperCode program
- Learned how memory cells work
- Mastered the art of character output
- Fixed common programming mistakes

**Key Takeaways:**

- Always initialize memory cells before output
- Use `>` to move between memory cells
- Each ASCII character has a specific value
- Debug by checking memory state

---

## 🚀 What's Next?

Ready to level up? Here's your learning path:

1. [Tutorial 02: Variables & Memory](tutorial-02-variables.md)
2. [Tutorial 03: Math Operations](tutorial-03-math.md)

---

## 📚 See Also

- [HyperCode Language Reference](../../docs/LANGUAGE_REFERENCE.md)
- [Troubleshooting Guide](../../docs/TROUBLESHOOTING.md)
- [Community Discord](https://discord.gg/hypercode)
- [More Examples](../../examples/)

---

## 🎓 Glossary

- **Memory Cell**: A storage location that holds a number (0-255)
- **ASCII**: American Standard Code for Information Interchange - maps numbers to
  characters
- **Pointer**: Indicates which memory cell is currently active
- **Output**: Displaying information to the user

---

## ❓ FAQ

**Q: Why does my program print nothing?** A: Check that you've incremented the memory
cell before using `.` to output.

**Q: What does the `>` symbol do?** A: It moves the pointer to the next memory cell to
the right.

**Q: Can I print multiple characters?** A: Yes! Set each character's ASCII value in
sequence, using `.` after each one.

---

## 🙏 Acknowledgments

Special thanks to:

- The Brainfuck community for the original language concept
- All contributors who helped improve these tutorials
- You, for taking the first step on your HyperCode journey!

---

**Ready to build something LEGENDARY?** 🚀👊

_Let's go, broski!_ ♾️
