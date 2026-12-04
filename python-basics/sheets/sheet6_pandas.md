# Sheet 6: pandas

Use pandas to answer questions about the 731 scam reports in `fraud_reports.csv`. The columns are the same as in sheet 4.

Start with **Level 1**. Go on to the next level when you've finished. Write each answer down in a sentence, with the numbers.

## Before you start

- **Jupyter:** the last line of each cell shows its answer.
- **IDLE:** put `print( )` around everything you want to see, for example `print(df.head())`.
- If you see `np.float64(1000.0)`, that's just the number 1000.0. Put `print( )` or `round( )` around it to tidy it up.

---

## Your tools

The examples use different columns from the questions, so you'll have to think about which column you need.

### Load the table

```python
import pandas as pd

df = pd.read_csv("fraud_reports.csv")
df.head()      # the first 5 rows
df.head(10)    # the first 10 rows
```

### How big is it?

```python
len(df)        # number of rows
df.shape       # (rows, columns)
df.columns     # the column names
```

### Pick columns

```python
df["notes"]                          # one column: one pair of brackets
df[["report_id", "case_status"]]     # several columns: two pairs of brackets
```

### Summarise a number column

```python
df["amount_recovered_ghs"].sum()      # add up
df["amount_recovered_ghs"].mean()     # average
df["amount_recovered_ghs"].median()   # middle value
df["amount_recovered_ghs"].max()      # biggest
df["amount_recovered_ghs"].min()      # smallest
round(df["amount_recovered_ghs"].mean())   # average, rounded
```

### Count each value

```python
df["reported_by"].value_counts()
```

### Sort

```python
df.sort_values("amount_recovered_ghs", ascending=False)   # biggest first
```

### Tidy up text

```python
df["reported_category"].str.lower()
```

### Charts

```python
df["reported_by"].value_counts().plot(kind="bar", title="Who reports scams")
```

**In IDLE**, add `import matplotlib.pyplot as plt` at the top and `plt.show()` after each chart.

---

## Level 1

**1.** How many reports are there, and how many columns?

**2.** What's the **average** claim (`claimed_amount_ghs`), rounded to a whole number?

**3.** What are the **biggest** and **smallest** claims?

**4.** How much money was **lost** in total? How much was **given back** in total?

**5.** What's the **median** claim? Why is it so different from the average?

---

## Level 2

**6.** What's the most common way to report a scam (`reported_via`)?

**7.** How many cases are still **open**?

**8.** What's the most common type of scam? Answer it twice: once with `reported_category` as it is, then again after `.str.lower()`. Why did the number change?

**9.** Show the **5 biggest** claims, with only these columns: `report_id`, `claimed_amount_ghs` and `reported_category`.

<details><summary>Hint for question 9</summary>

Sort first, then pick the columns, then `.head()`. You can put them all on one line: `df.sort_values(...)[[...]].head()`.

</details>

---

## Level 3: Filtering

Filtering keeps only the rows you want. It takes two steps.

**Step 1.** Ask a question of every row. You get `True` or `False` for each one:

```python
df["amount_recovered_ghs"] > 0
```

**Step 2.** Put the question inside `df[ ]`. pandas keeps only the `True` rows, and gives you a new, smaller table:

```python
got_money = df[df["amount_recovered_ghs"] > 0]
len(got_money)
```

For text, use `==` (two equals signs), and match the text exactly:

```python
by_branch = df[df["reported_via"] == "branch"]
by_branch["amount_recovered_ghs"].sum()
```

Every tool you know works on the new table.

**10.** How many claims are **over GHS 10,000**?

**11.** What's the **average claim** for confirmed scams only (`case_status` is `closed_confirmed`)?

**12.** What's the **biggest** claim reported by a family member (`reported_by` is `family_member`)?

**13.** What's the **average** claim when the fraud team reports it (`fraud_team`)? Compare it with your answer to question 2. Why might it be so different?

<details><summary>Hint for question 13</summary>

Filter first and store it: `team = df[df["reported_by"] == "fraud_team"]`. Then find the average of the claims in `team`.

</details>

**14.** How much money was **given back** on rejected cases (`closed_rejected`)?

**15.** How many reports got **any** money back?

**16.** Among reports made through the **app**, what's the most common type of scam? (Use `.str.lower()`.)

<details><summary>Hint for question 16</summary>

Filter to the app reports first. Then use `.str.lower().value_counts()` on the category column of the new table.

</details>

**17.** **Stretch:** how many reports were made through the app **and** claim more than GHS 5,000?

<details><summary>Hint for question 17</summary>

`&` means "and". Each question needs its own round brackets: `df[(question 1) & (question 2)]`.

</details>

---

## Charts

Make these charts:

**18.** A bar chart of how scams get reported (`reported_via`).

**19.** A chart of what happened to the cases (`case_status`). Try `kind="barh"` for bars that go sideways.

**20.** A chart of the scam types, after `.str.lower()`. Which bars should really be one bar?

**21.** A histogram of the claims: `df["claimed_amount_ghs"].plot(kind="hist", bins=30)`. How does it help explain question 5?

**22.** **Stretch:** a chart of the scam types for **app reports only**.

