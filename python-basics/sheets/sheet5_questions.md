# Sheet 5: Be the analyst

Now you're the data analyst. Use the same file and what you learned in sheet 4 to answer these questions. There's no **You should see** this time. Your teacher has the answers.

For each question:
1. Write the code in your `reports.py` file, under a comment like `# Question 1`.
2. Write your answer down in a sentence, with the numbers.

Start at question 1 and go in order. They get harder.

---

## Question 1: Open cases

How many reports are still **open**? What **percentage** of all reports is that, to 1 decimal place?

---

## Question 2: Getting money back

Look only at the reports with `case_status` equal to `closed_confirmed` (it was a scam).

1. How much money did these customers lose in total?
2. How much did they get back?
3. Now do the same for `closed_rejected`. What do you notice?

---

## Question 3: The busiest month

Which month had the **most** reports? How many?

Then look at all the months. Is anything strange? Why might it have happened?

<details><summary>Hint for question 3</summary>

Count by month like sheet 4, exercise 4.10, but with `[:7]`. Then find the biggest count like exercise 4.8: start with `best = ""`, and in a loop over the dictionary keep the month with the biggest count.

</details>

---

## Question 4: MoMo

How many reports mention **MoMo** in their `notes`? Some people write `MoMo`, others `momo` or `MOMO`. Count them all.

<details><summary>Hint for question 4</summary>

`"momo" in text` is `True` if the text contains "momo". Use `.lower()` on the notes first.

</details>

---

## Question 5: The same person again

Some customers reported a scam more than once.

1. Which customer made the **most** reports, and how many?
2. How many customers reported **more than once**?

<details><summary>Hint for question 5</summary>

Count reports per `customer_id` with a dictionary. Then loop over the dictionary twice: once to find the biggest count, once to count the customers whose count is bigger than 1.

</details>

---

## Question 6: Big claims

In sheet 4, exercise 4.9, you counted the claims over GHS 10,000.

1. What **percentage of the reports** are over GHS 10,000?
2. What **percentage of all the money lost** comes from those claims?

What does that tell you?

---

## Question 7: Who loses most?

Work out the **average** claim for each value of `reported_by`. Which group has the biggest average? Why might that be?

<details><summary>Hint for question 7</summary>

Use two dictionaries: one to add up the amounts for each group, one to count the reports for each group. Then divide one by the other.

</details>

---

## Question 8: Challenge: the worst scam

Use your `clean()` function from sheet 4, exercise 4.12.

1. Which type of scam lost the **most money in total**?
2. Which type has the **biggest average** claim?

Are they the same? What would you tell the bank to warn its customers about first?

---

## Question 9: Your own question

Write your own question about the data. Answer it with Python. Be ready to explain your answer to the class.
