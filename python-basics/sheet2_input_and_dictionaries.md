# Sheet 2: Input and dictionaries

Each exercise shows you an idea with an example, then asks you to write your own code. Check your output matches **You should see**. Work in pairs.

---

## Part A: Asking the user with `input`

### 2.1 Your first input

`input()` shows a message, waits for the user to type something and press Enter, then gives you what they typed.

```python
colour = input("What is your favourite colour? ")
print(f"You like {colour}")
```

**Your turn.** Ask the user for their name, then say hello to them.

If you type `Ama`, you should see:
```
What is your name? Ama
Hello, Ama!
```

---

### 2.2 Input is always text

`input()` **always** gives you a string, even if the user types a number. To do maths with it, turn it into a number with `int()` (whole numbers) or `float()` (decimals).

```python
number = int(input("Type a number: "))
print(number * 2)
```

**Your turn.**
1. Ask the user their age, then print how old they will be next year.
2. Now remove the `int( )` and run it again. Read the error message. What is it telling you?

If you type `21`, you should see:
```
How old are you? 21
Next year you will be 22
```

---

### 2.3 Two inputs

**Your turn.** Ask for two numbers (they can have decimals) and print them added together.

If you type `2.5` and `4`, you should see:
```
First number: 2.5
Second number: 4
2.5 + 4.0 = 6.5
```

---

### 2.4 Input and if

**Your turn.** Ask for a whole number. Print whether it is even or odd. (Hint: use `%` from sheet 1.)

If you type `7`, you should see:
```
Type a number: 7
7 is odd
```

---

## Part B: Dictionaries

### 2.5 Making a dictionary

A list finds things by **position** (0, 1, 2...). A dictionary finds things by **name**. Each entry is a **key** and a **value**, written `key: value`, inside curly brackets `{ }`.

```python
capitals = {"Ghana": "Accra", "Nigeria": "Lagos", "Togo": "Lome"}
print(capitals["Ghana"])          # Accra
capitals["Kenya"] = "Nairobi"     # add a new entry
capitals["Nigeria"] = "Abuja"     # change an entry (fix a mistake)
print(len(capitals))              # 4
```

**Your turn.** Make a dictionary `ages = {"Ama": 21, "Kofi": 19, "Yaw": 23}`. Then:
1. Print Kofi's age.
2. Add Esi, who is 20. Print the whole dictionary.
3. Ama has had a birthday. Change her age to 22. Print the whole dictionary.
4. Print how many people are in the dictionary.

You should see:
```
19
{'Ama': 21, 'Kofi': 19, 'Yaw': 23, 'Esi': 20}
{'Ama': 22, 'Kofi': 19, 'Yaw': 23, 'Esi': 20}
4
```

---

### 2.6 Looping over a dictionary

`.items()` gives you each key and value together.

```python
for country, capital in capitals.items():
    print(f"The capital of {country} is {capital}")
```

**Your turn.** Loop over your `ages` dictionary from 2.5 and print a sentence for each person.

You should see:
```
Ama is 22 years old
Kofi is 19 years old
Yaw is 23 years old
Esi is 20 years old
```

---

### 2.7 A price list

**Your turn.** A shop has this price list in cedis:

```python
prices = {"bread": 15, "milk": 12, "eggs": 40, "rice": 85}
```

1. Print the price of eggs.
2. A customer's basket is `basket = ["bread", "eggs", "eggs", "rice"]`. Loop through the basket, look up each item's price in `prices`, and add up the total. Print it.

You should see:
```
40
Total: GHS 180
```

---

### 2.8 Is it in the dictionary?

`in` checks whether a key exists. It gives `True` or `False`.

```python
print("Ghana" in capitals)   # True
print("France" in capitals)  # False
```

**Your turn.**
1. Print whether `"milk"` is in `prices`, then whether `"sugar"` is.
2. Ask the user what they want to buy. If the shop sells it, print the price. If not, print a sorry message.

You should see:
```
True
False
```

If you type `milk`:
```
What do you want to buy? milk
milk costs GHS 12
```

If you type `sugar`:
```
What do you want to buy? sugar
Sorry, we don't sell sugar
```

---

### 2.9 Counting with a dictionary

Dictionaries are great for counting. For each item, if it's already in the dictionary, add 1. If it isn't, start it at 1.

```python
votes = ["yes", "no", "yes"]
counts = {}
for vote in votes:
    if vote in counts:
        counts[vote] = counts[vote] + 1
    else:
        counts[vote] = 1
print(counts)   # {'yes': 2, 'no': 1}
```

**Your turn.**
1. Count each fruit in `fruits = ["mango", "banana", "mango", "orange", "banana", "mango"]`.
2. Count each letter in the word `"banana"`. (A loop over a string gives you one letter at a time.)

You should see:
```
{'mango': 3, 'banana': 2, 'orange': 1}
{'b': 1, 'a': 3, 'n': 2}
```

---

### 2.10 Challenge: a shop till

`while True:` repeats forever, until you use `break` to stop it.

**Your turn.** Using `prices` from 2.7, keep asking the user for an item until they type `done`. Add each item's price to a running total and print it. If the shop doesn't sell the item, say so. At the end, print the amount to pay.

If you type `sugar`, `bread`, `rice`, then `done`, you should see:
```
Item (or 'done'): sugar
Sorry, we don't sell sugar
Item (or 'done'): bread
Added bread. Total so far: GHS 15
Item (or 'done'): rice
Added rice. Total so far: GHS 100
Item (or 'done'): done
Please pay GHS 100
```
