# Python basics

Everything here runs with plain Python. You don't need to install anything else.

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

To get a file: open it on GitHub, click the download button ("Download raw file"), then open it in IDLE and press F5.

## Errors are normal

Every programmer sees red error messages every day. Read the last line: it tells you what went wrong, and the line number tells you where. The usual causes are a typo, a missing bracket or quote mark, or a capital letter in the wrong place.

---

## Exercises

Work in pairs. Do them in order. Stuck for more than 5 minutes? Ask your neighbour, then ask me.

### 1. Print and maths

```python
print("Hello, Ghana!")
print(250 * 12)
```

1. Print your name.
2. You save GHS 150 a week. How much is that in a year (52 weeks)?
3. A phone costs GHS 2,400. You pay it off over 6 months. How much is each month?

### 2. Variables and types

```python
name = "Ama"         # str: text
age = 21             # int: a whole number
balance = 500.50     # float: a number with a decimal point
is_student = True    # bool: True or False
print(type(balance))
```

1. Make one variable of each type about yourself and print each one.
2. Print the `type()` of each. Do they match the comments above?
3. Add 100 to `balance` and print the new balance.

### 3. Joining text and numbers

```python
name = "Kofi"
amount = 50
print(f"You have sent GHS {amount} to {name}")
```

1. Print a message like a MoMo receipt: "You have sent GHS 50 to Kofi. Your new balance is GHS 450."
2. Use variables for the name, the amount and the balance, so you only change them in one place.

### 4. Asking the user: `input`

```python
name = input("What is your name? ")
amount = float(input("How much do you want to send? "))
print(f"Sending GHS {amount} to {name}")
```

`input` always gives you text. `float(...)` turns it into a number so you can do maths with it.

1. Ask for an amount and print the amount plus a 1% fee.
2. What happens if you remove `float(...)` and add 10 to the amount? Read the error.

### 5. Making decisions: `if`

```python
amount = float(input("Amount: "))
if amount >= 5000:
    print("Warning: is this a scam?")
else:
    print("Payment sent")
```

The spaces at the start of the line matter. They show which lines belong to the `if`.

1. Run it with 100, then 5000, then 9000.
2. Change the rule so the warning shows for 1,000 or more.
3. Add `elif` for a middle band: 1,000 to 4,999 shows "Please double-check the name."

### 6. Lists and `for` loops

```python
payments = [50, 200, 7000, 30, 1500]
for amount in payments:
    print(amount)
```

1. Add up all the payments with a loop. (Start with `total = 0`.)
2. Find the biggest payment. (Check your answer with `max(payments)`.)
3. Count how many payments would get a warning under the GHS 5,000 rule.

### 7. Files

```python
with open("receipt.txt", "w") as f:
    f.write("Sent GHS 50 to Kofi\n")
```

1. Run it, then find `receipt.txt` on your laptop. (It's in the same folder as your code.)
2. Change `"w"` to `"a"` and run it three times. What changed?
3. Read the file back:
   ```python
   with open("receipt.txt") as f:
       print(f.read())
   ```

### Stretch

1. Ask for 5 payment amounts with a loop, save them in a list, then print the total and the biggest.
2. Write each payment from your list to a file, one per line.
3. Change the colours or numbers in `01_spiral.py` and make your own pattern.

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
