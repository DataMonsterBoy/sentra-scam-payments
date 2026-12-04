# Sheet 4: Real data

You'll use Python on a real-looking file of **731 scam reports**. Each report is a customer telling the bank that they've lost money to a scam.

Check your output matches **You should see**. Work in pairs, but type the code yourself.

## Before you start

1. Make a new folder, for example `data_work`.
2. Put `fraud_reports.csv` in that folder.
3. In IDLE: File → New File, then save it **in the same folder** as `reports.py`.
4. Put all your code for this sheet in that one file. Press **F5** to run it.

If you see `FileNotFoundError`, your `.py` file and the CSV are not in the same folder.

**Never print the whole file.** It has 731 rows. Print a few at a time.

## The columns

| Column | What it means |
|---|---|
| `report_id` | The report's ID, like `R000001` |
| `customer_id` | The customer who lost money |
| `reported_at` | Date and time of the report |
| `reported_via` | How it was reported: `call_centre`, `branch`, `app` or `internal_review` (the bank found it itself) |
| `reported_by` | Who reported it: `customer`, `family_member`, `fraud_team` or `other` |
| `reported_category` | The type of scam, typed in by a member of staff |
| `claimed_amount_ghs` | How much money the customer says they lost, in cedis |
| `notes` | What happened, in words |
| `case_status` | What happened to the case: `open`, `closed_confirmed` (it was a scam), `closed_rejected` (it wasn't), `closed_insufficient_info` (not enough information) |
| `amount_recovered_ghs` | How much money the customer got back |
| `closed_at` | When the case was closed (blank if still open) |

---

## 4.1 Reading the file

The `csv` module comes with Python. `csv.DictReader` turns each line of the file into a dictionary, and `list()` puts them all in one list.

**Your turn.** Type this at the top of your file and run it.

```python
import csv

f = open("fraud_reports.csv")
rows = list(csv.DictReader(f))
f.close()

print(len(rows))
```

You should see:
```
731
```

Keep these lines at the top of your file. Every exercise below uses `rows`.

---

## 4.2 One row is a dictionary

Each row is a dictionary. The column names are the keys.

```python
first = rows[0]
print(first["reported_by"])   # customer
```

**Your turn.**
1. Print the `report_id`, `reported_via` and `claimed_amount_ghs` of the **first** report, on one line.
2. Do the same for the **last** report. (Remember `[-1]` from sheet 1.)

You should see:
```
R000001 call_centre 1650.0
R000731 call_centre 8055.0
```

---

## 4.3 Looping over rows

`rows[:5]` is the first 5 rows.

**Your turn.** Loop over the first 5 rows. Print the date and the claimed amount of each.

You should see:
```
2025-01-09 06:21:05 1650.0
2025-01-09 16:24:55 900.0
2025-01-11 10:58:31 400.0
2025-01-11 15:02:25 900.0
2025-01-15 16:17:26 34.0
```

---

## 4.4 Counting with if

This counts the reports made by customers:

```python
count = 0
for row in rows:
    if row["reported_by"] == "customer":
        count = count + 1
print(count)   # 654
```

**Your turn.** Count how many reports came in at a **branch**. Then count how many came through the **app**.

You should see:
```
Branch: 182
App: 166
```

---

## 4.5 Counting everything with a dictionary

Counting one value at a time is slow. Use a dictionary to count every value at once, like sheet 2, exercise 2.9.

**Your turn.**
1. Count the reports for every value of `reported_via`. Print the dictionary.
2. Do the same for `case_status`.

You should see:
```
{'call_centre': 352, 'branch': 182, 'app': 166, 'internal_review': 31}
{'closed_confirmed': 496, 'closed_insufficient_info': 61, 'closed_rejected': 99, 'open': 75}
```

<details><summary>Hint for 4.5</summary>

Start with `counts = {}`. Inside the loop, set `via = row["reported_via"]`. If `via` is already in `counts`, add 1. If not, set it to 1.

</details>

---

## 4.6 Numbers in a CSV are text

Everything you read from a CSV is **text**, just like `input()`. To do maths, use `float()`.

```python
amount = float(rows[0]["claimed_amount_ghs"])
print(amount * 2)   # 3300.0
```

**Your turn.**
1. Add up `claimed_amount_ghs` for every report. Print the total, rounded with `round()`.
2. Add up `amount_recovered_ghs` the same way.
3. Print what percentage of the money was given back: `given back / lost * 100`, rounded to 1 decimal place.

You should see:
```
Total lost: GHS 2255886
Total given back: GHS 150746
Percent given back: 6.7
```

<details><summary>Hint for 4.6</summary>

`round(6.6823, 1)` gives `6.7`. Start with `total = 0`, then inside the loop: `total = total + float(row["claimed_amount_ghs"])`.

</details>

---

## 4.7 Average

**Your turn.** Use your total from 4.6 and `len(rows)` to print the average claim, rounded to a whole number.

You should see:
```
Average claim: GHS 3086
```

---

## 4.8 Biggest and smallest

**Your turn.** Find the report with the **biggest** claim and the report with the **smallest** claim. For each one, print the amount, the report ID and the notes.

You should see:
```
Biggest: 58309.0 R000198
Raised by fraud operations after reviewing a warned payment. Customer was told his account needed upgrading before withdrawal. Paid multiple times.
Smallest: 18.0 R000685
Customer unhappy with service received from a contractor. Not a scam.
```

<details><summary>Hint for 4.8</summary>

Like sheet 1, exercise 1.7, but keep the whole row, not just the number. Start with `biggest = rows[0]`. In the loop, if this row's amount is bigger than `biggest`'s amount, set `biggest = row`. Remember `float()` on both amounts.

</details>

---

## 4.9 Counting big claims

**Your turn.** Count how many reports claim **more than** GHS 10,000.

You should see:
```
Claims over GHS 10,000: 52
```

---

## 4.10 Slicing text

You can slice text like a list. `[:4]` takes the first 4 characters.

```python
date = "2025-01-09 06:21:05"
print(date[:4])    # 2025
print(date[5:7])   # 01
```

**Your turn.** Count the reports in each **year**. Print the dictionary.

You should see:
```
{'2025': 467, '2026': 264}
```

---

## 4.11 Messy data

**Your turn.** Count the reports for every value of `reported_category`, like 4.5. Print how many different values there are, then each value and its count.

You should see `31` on the first line, then a long list. Look at it closely: `Purchase scam`, `purchase scam`, `PURCHASE` and `purchase_scam` are the same type of scam, typed by different people. Some are blank.

**Real data is messy.** Cleaning it is a big part of a data analyst's job.

---

## 4.12 Challenge: cleaning the data

**Your turn.** Write a function `clean(category)` that:
1. changes the text to lower case
2. replaces `_` with a space (use `.replace("_", " ")`)
3. returns `"unknown"` if the text is blank
4. uses this dictionary to fix the short names:

```python
fixes = {
    "purchase": "purchase scam",
    "others": "other",
    "investment": "investment scam",
    "momo reversal": "momo reversal scam",
    "crypto": "crypto scam",
    "romance": "romance scam",
}
```

Test it with `print(clean("PURCHASE_SCAM"))`, `print(clean(""))` and `print(clean("Purchase"))`. Then repeat 4.11 using `clean(row["reported_category"])`.

You should see:
```
purchase scam
unknown
purchase scam
10
223 purchase scam
92 unknown
68 momo reversal scam
150 other
61 impersonation
41 online shopping
60 investment scam
8 crypto scam
24 romance scam
4 wrong transfer
```

From 31 messy types down to 10 clean ones.

<details><summary>Hint for 4.12</summary>

After the lower case, replace and blank steps: `if category in fixes:` then `category = fixes[category]`. Return `category` at the end.

</details>
