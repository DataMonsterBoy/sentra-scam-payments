# Homework: payments

Work in your group. Hand it in by the **end of Thursday**.

This time you'll look at a new table: `payments.csv`, the money people sent.

**Where is it?** It's in the `data` folder you got when you unzipped `sentra_data.zip`. If you don't have it, go to [github.com/DataMonsterBoy/sentra-scam-payments](https://github.com/DataMonsterBoy/sentra-scam-payments), click `sentra_data.zip`, then click the download button. It's about 45 MB. Right-click the zip file and choose **Extract All**.

Everyone does **Parts 1 to 3**. Part 4 is extra, for when you've finished.

## What to hand in

- **One Python file for the whole group** (`.py` or `.ipynb`).
- Call it after your group, for example `group3_homework.py`.
- Put **everyone's names** in a comment at the top:

```python
# Group 3: Ama, Kofi, Esi, Kwame
```

- Send it to your teacher on WhatsApp or by email.

---

## Part 1: Fix the code

Each piece of code has **one** mistake. Copy it, run it, and read the error. Then fix it, and write a comment saying what was wrong.

**Bug 1.**

```python
total_paid = 250 + 400
print(totl_paid)
```

**Bug 2.** This one gives no error, but nothing appears. Why?

```python
def welcome(name):
    print("Welcome to Sentra,", name)
```

**Bug 3.**

```python
channels = ["app", "ussd", "branch]
print(len(channels))
```

**Bug 4.**

```python
amount = 500
print("You sent GHS " + amount)
```

<details><summary>Hint for bug 4</summary>

You can't join text and a number with `+`. Use a comma instead, or turn the number into text with `str(amount)`.

</details>

---

## Part 2: Load the payments

```python
import pandas as pd

# the location of the payments data
filelocation = r"C:\Users\Ama\Downloads\data\payments.csv"  # Change to the path on your laptop!

df = pd.read_csv(filelocation, nrows=100000)
```

Keep the `r` before the quotes. Without it, the `\` in a Windows path gives an error.

The file is very big, with over a million payments. `nrows=100000` reads only the **first 100,000**, so it doesn't slow your laptop down. Keep `nrows=100000`, so everyone gets the same answers.

These payments are from **January and February 2025**. The most useful columns are:

| Column | What it is |
|---|---|
| `amount_ghs` | How much was sent, in cedis |
| `channel` | How it was sent: `app`, `ussd`, `internet` or `branch` |
| `status` | Whether it went through: `completed`, `failed` or `cancelled` |
| `reference` | What the person typed to say what the payment was for |

There are other columns too. Some questions ask you to find them.

Two more bugs to fix. These need the table:

**Bug 5.**

```python
df["Amount_GHS"].sum()
```

**Bug 6.** No error, but the first line it prints says `<bound method`. It should show only the first 5 rows. What's missing?

```python
print(df.head)
```

---

## Part 3: Questions

Use your pandas tools from sheet 6 in `python-basics`.

### How much?

**1.** How many payments are in your table?

**2.** How much money was sent in total? Round it to a whole number.

**3.** What's the average payment? Round it to a whole number.

**4.** What's the median payment?

**5.** What's the biggest payment?

### Count and find

**6.** Which channel do people use the most?

**7.** How many payments failed?

**8.** Which column tells you whether the name the customer typed **matched** the name on the other person's account?

**9.** How many payments have the name check result `no_match`?

**10.** Which column tells you whether the app **showed the customer a warning**?

**11.** What's the most common reference, after `.str.lower()`?

### Filtering

**12.** How many payments were for exactly GHS 0?

<details><summary>Hint for question 12</summary>

Filter first and store it: `zero = df[df["amount_ghs"] == 0]`. Then use `len(zero)`.

</details>

**13.** How many payments were over GHS 10,000?

### Make your own column

You can make a new column from an old one. This makes a column that is `True` for payments over GHS 500:

```python
df["over_500"] = df["amount_ghs"] > 500
df["over_500"].value_counts()
```

**14.** Make a column called `big_payment` that is `True` for payments over GHS 5,000. How many are `True`?

### The mystery payment

**15.** One payment in the `review_outcome` column is marked `confirmed_scam`. How much was it for?

---

## Part 4: Extra

Finished? Try these.

**16.** How much money was sent through USSD in total?

**17.** What's the average payment through a branch? Round it to a whole number.

**18.** Look at the mystery payment from question 15 again. What warning signs can you see in its other columns?

**19.** How many payments got a warning but still went through (`completed`)?

<details><summary>Hint for question 19</summary>

`&` means "and". Each part needs its own round brackets: `df[(question 1) & (question 2)]`.

</details>

### Look it up

These use code we haven't done in class. Search Google or ask an AI, for example *"pandas how to count missing values"*. The code is short. Make sure you understand it before you use it.

**20. Look it up.** How many references are missing?

**21. Look it up.** Which column is completely empty?

**22. Look it up.** How many **different** references are there?

**23. Look it up.** Which day of the week has the most payments? (You'll need to change `created_at` into dates first.)
