# Sheet 1: Recap

Each exercise shows you an idea with an example, then asks you to write your own code. Check your output matches **You should see**. Work in pairs.

---

## 1.1 Maths

Python can do maths with `+`, `-`, `*` (times) and `/` (divide).

```python
x = 10
y = 4
print(x + y)
```

**Your turn.** Make two variables, `a = 7` and `b = 3`. Print `a` plus `b`, then `a` minus `b`, then `a` times `b`, then `a` divided by `b`.

You should see:
```
10
4
21
2.3333333333333335
```

---

## 1.2 Whole-number division and remainders

`//` divides and throws away the remainder. `%` gives you **only** the remainder.

```python
print(10 // 3)   # 3, because 3 goes into 10 three times
print(10 % 3)    # 1, because 10 = 3 x 3, remainder 1
```

**Your turn.**
1. Print `17 // 5` and `17 % 5`.
2. A number is **even** if dividing it by 2 leaves no remainder. Print `20 % 2` and `21 % 2`.

You should see:
```
3
2
0
1
```

---

## 1.3 Types

Every value has a type. `int` is a whole number, `float` has a decimal point, and `str` (string) is text in quotes. `type()` tells you which one you have.

```python
print(type(3.5))   # <class 'float'>
```

You can change a type: `int("5")` turns the text `"5"` into the number `5`, and `str(5)` turns the number into text.

**Your turn.**
1. Print the type of `7`, then of `7.0`, then of `"7"`.
2. Print `"7" + "3"`. (Two strings joined together.)
3. Print `int("7") + 3`. (A number added to a number.)
4. Print `str(7) + "3"`.

You should see:
```
<class 'int'>
<class 'float'>
<class 'str'>
73
10
73
```

---

## 1.4 Strings

You can put variables inside text with an f-string: put `f` before the quotes and the variable in `{ }`. `len()` counts the letters. `.upper()` makes capitals. `[0]` gets the first letter and `[-1]` gets the last.

```python
word = "Ghana"
print(f"I love {word}")   # I love Ghana
print(len(word))          # 5
print(word[0])            # G
print(word[-1])           # a
```

**Your turn.** Make a variable `city = "Kumasi"`. Then print:
1. `I live in Kumasi`, using an f-string.
2. How many letters are in `city`.
3. `city` in capital letters.
4. The first letter.
5. The last letter.
6. The third letter. (Careful: counting starts at 0, so the first letter is `[0]`.)

You should see:
```
I live in Kumasi
6
KUMASI
K
i
m
```

---

## 1.5 Lists

A list holds many values. You get items out by their position (the **index**), counting from 0. Negative numbers count from the end: `[-1]` is the last item, `[-2]` the one before it.

```python
colours = ["red", "gold", "green", "black"]
print(colours[0])    # red
print(colours[-1])   # black
colours.append("white")   # adds to the end
print(colours[1:3])  # items 1 and 2: ['gold', 'green']
```

`[1:3]` is a **slice**. It starts at index 1 and stops **before** index 3.

**Your turn.** Make `numbers = [4, 8, 15, 16, 23, 42]`. Then print:
1. The first item.
2. The last item.
3. The third item from the start.
4. The second item from the end.
5. How many items are in the list, using `len()`.
6. Add `50` to the end with `.append()`, then print the whole list.
7. The items at index 1, 2 and 3, using a slice.

You should see:
```
4
42
15
23
6
[4, 8, 15, 16, 23, 42, 50]
[8, 15, 16]
```

---

## 1.6 For loops with `range`

`range(5)` gives the numbers 0, 1, 2, 3, 4. It stops **before** 5. `range(2, 5)` gives 2, 3, 4.

```python
for i in range(3):
    print("Hello")    # prints Hello three times
```

The spaces before `print` matter. They show which lines are inside the loop.

**Your turn.**
1. Print the numbers 0 to 4 with a loop.
2. Print the numbers 1 to 10 with a loop.
3. Print the squares of 1 to 5 (each number times itself).

You should see:
```
0
1
2
3
4
1
2
3
4
5
6
7
8
9
10
1
4
9
16
25
```

---

## 1.7 Loops over a list

A loop can go through every item in a list. To add things up, start with a variable at 0 and add to it each time round the loop.

```python
ages = [20, 25, 30]
total = 0
for age in ages:
    total = total + age
print(total)   # 75
```

**Your turn.** Make `prices = [12, 45, 7, 30, 18, 25]`. Write a separate loop for each of these and **don't use** `sum()`, `max()` or `min()`.

1. Add up all the prices with a loop. Print the total.
2. Keep track of the largest price with an `if` statement and print it at the end. (Hint: start with `largest = prices[0]`, then inside the loop, if the price is bigger than `largest`, replace `largest`.)
3. Do the same for the smallest price.
4. Count how many prices are more than 20. (Start with `count = 0`.)
5. Print the average price: the total divided by how many prices there are.

You should see:
```
137
45
7
3
22.833333333333332
```

When you've finished, check your answers with `sum(prices)`, `max(prices)` and `min(prices)`.

---

## 1.8 If, elif, else

`if` checks something. `elif` ("else if") checks something else if the first wasn't true. `else` catches everything left over.

```python
temperature = 28
if temperature >= 30:
    print("Hot")
elif temperature >= 20:
    print("Warm")
else:
    print("Cool")
```

**Your turn.** Loop through `scores = [85, 62, 47, 70, 91]`. For each score, print the score and a grade:
- 70 or more is `A`
- 50 to 69 is `B`
- below 50 is `C`

You should see:
```
85: A
62: B
47: C
70: A
91: A
```

---

## 1.9 Putting it together

**Your turn.** Print all the even numbers from 1 to 20 using a loop, an `if` and `%`.

You should see:
```
2
4
6
8
10
12
14
16
18
20
```

---

## 1.10 Challenge: FizzBuzz

A classic programming puzzle. **Your turn.** For each number from 1 to 15:
- if it divides by 3 **and** by 5, print `FizzBuzz`
- otherwise, if it divides by 3, print `Fizz`
- otherwise, if it divides by 5, print `Buzz`
- otherwise, print the number

You should see:
```
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```
