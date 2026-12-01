# Python basics

Everything here runs with plain Python. You don't need to install anything else.

**On your laptop**, double-click `README.html` or any `sheet...html` file to read it properly in your browser. The `.md` files look messy in Notepad.

## How to run Python: IDLE

IDLE comes with Python. On Windows, search the Start menu for **IDLE**.

- **The shell** (the window that opens first): type a line, press Enter, and it runs straight away. Good for trying things.
- **A file**: File → New File, type your code, save it, then press **F5** to run it. Use this for anything longer than a few lines.

To copy code from this page, hover over a code box and click the copy button in its top-right corner.

## Demos

| File | What it does |
|---|---|
| `01_spiral.py` | Draws a spiral in the colours of the Ghana flag |
| `02_ghana_flag.py` | Draws the flag of Ghana |
| `03_million_payments.py` | Reads all 1.17 million Sentra payments in a few seconds. Needs `sentra_data.zip` in the same folder, or one folder up |
| `04_mini_momo.py` | A tiny mobile money app with a scam check. You'll build your own by the end of the week |
| `05_talking_laptop.py` | Makes your laptop talk. Type something and it says it out loud |

To get a file: open it on GitHub, click the download button ("Download raw file"), then open it in IDLE and press F5.

## Errors are normal

Every programmer sees red error messages every day. Read the last line: it tells you what went wrong, and the line number tells you where. The usual causes are a typo, a missing bracket or quote mark, or a capital letter in the wrong place.

---

## Day 1 notebook

[day1_notebook.ipynb](day1_notebook.ipynb): the code from the first class. Open it in Jupyter, or read it on GitHub.

## Exercise sheets

Do them in order. Each exercise explains one idea, gives an example, then asks you to write your own code. Check your output against **You should see**.

| Sheet | Covers |
|---|---|
| [Sheet 1: Recap](sheet1_recap.md) | Maths, types, strings, lists, loops, if |
| [Sheet 2: Input and dictionaries](sheet2_input_and_dictionaries.md) | Asking the user for input, storing things by name, counting |
| [Sheet 3: Functions](sheet3_functions.md) | Writing your own functions |

## Project

[Turtle race](turtle_race.md): build a racing game step by step, then add your own twist.

---

## Project: build your own Mini MoMo

Build it step by step. Get each step working before you start the next one. `04_mini_momo.py` is one finished version, but try not to look until you're stuck.

1. **Balance.** Make a `balance` variable and print it nicely.
2. **Send money.** Ask who to send to and how much. Take it off the balance and print a receipt.
3. **Not enough money.** If the amount is bigger than the balance, say so and don't send it.
4. **Menu.** Use a `while True:` loop to show "1. Check balance, 2. Send money, 3. Exit" until the user picks 3.
5. **Scam check.** Show a warning if the amount is GHS 5,000 or more. Ask "Are you sure?" and cancel if they say no.
6. **New payees.** Keep a list of names you've paid. Warn if the name is new and the amount is GHS 1,000 or more.
7. **Statement.** Save every payment to a file. When the app starts, read the file so it remembers who you've paid.

**Ideas for more:** a PIN to log in, a daily limit, a "show my statement" option, your own scam rules. Look at the Sentra data for ideas: what do scam payments have in common?
