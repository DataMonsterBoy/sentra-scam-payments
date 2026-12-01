# Sheet 3: Functions

A function is a piece of code with a name. You write it once, then use it as many times as you like. You've already used functions: `print()`, `len()` and `input()`.

Check your output matches **You should see**. Work in pairs.

---

## 3.1 Your first function

`def` makes a function. The name in brackets is a **parameter**: a value you pass in when you use the function.

```python
def shout(word):
    print(word.upper())

shout("hello")   # HELLO
shout("accra")   # ACCRA
```

**Your turn.** Write a function `greet(name)` that prints a hello message. Use it twice.

You should see:
```
Hello, Ama!
Hello, Kofi!
```

---

## 3.2 Giving back a value with `return`

`print` shows a value on the screen. `return` gives the value back, so you can store it and use it later.

```python
def double(number):
    return number * 2

answer = double(5)
print(answer + 1)   # 11
```

**Your turn.** Write a function `add(a, b)` that returns `a` plus `b`.
1. Print `add(2, 3)`.
2. Store `add(10, 20)` in a variable called `result`, then print `result` times 2.

You should see:
```
5
60
```

---

## 3.3 Two parameters

**Your turn.** Write a function `area(width, height)` that returns the area of a rectangle (width times height). Print `area(4, 5)` and `area(10, 3)`.

You should see:
```
20
30
```

---

## 3.4 Returning True or False

**Your turn.** Write a function `is_even(number)` that returns `True` if the number is even and `False` if not. Print `is_even(4)` and `is_even(7)`.

You should see:
```
True
False
```

---

## 3.5 A function with a loop

**Your turn.** Write a function `largest(numbers)` that takes a list and returns the biggest number. Use a loop and an `if`, like sheet 1 exercise 1.7. Don't use `max()`.

Print `largest([3, 9, 2, 7])` and `largest([-5, -2, -8])`.

You should see:
```
9
-2
```

---

## 3.6 Average

**Your turn.** Write a function `average(numbers)` that returns the average of a list. Print `average([2, 4, 6, 8])`.

You should see:
```
5.0
```

---

## 3.7 Challenge: counting vowels

`in` works on strings too: `"a" in "aeiou"` is `True`.

**Your turn.** Write a function `count_vowels(word)` that returns how many of the letters a, e, i, o and u are in a word.
1. Print `count_vowels("banana")`.
2. Print `count_vowels("Accra")`. Why is the answer 1 and not 2?
3. Fix it by passing `"Accra".lower()` instead.

You should see:
```
3
1
2
```
