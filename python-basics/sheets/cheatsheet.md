# Python cheat sheet

## Running your code

In IDLE: File → New File, type, save, press **F5**. Errors are normal: read the **last line** and the **line number**.

## Print and maths

```python
print("Hello")
print(7 + 3, 7 - 3, 7 * 3, 7 / 3)
print(7 // 3)   # 2: divide, no remainder
print(7 % 3)    # 1: only the remainder
```

## Variables and types

```python
age = 21          # int: whole number
price = 9.99      # float: has a decimal point
name = "Ama"      # str: text, in quotes
happy = True      # bool: True or False
print(type(age))  # <class 'int'>
int("5")          # text to whole number
float("2.5")      # text to decimal
str(5)            # number to text
```

## Strings

```python
city = "Accra"
print(f"I live in {city}")  # f-string
len(city)        # 5
city.upper()     # ACCRA
city[0]          # A (first)
city[-1]         # a (last)
```

## Lists

```python
nums = [4, 8, 15, 16]
nums[0]          # 4 (first)
nums[-1]         # 16 (last)
nums[1:3]        # [8, 15]
nums.append(23)  # add to the end
len(nums)        # how many
```

## For loops

```python
for n in nums:          # each item
    print(n)

for i in range(5):      # 0 1 2 3 4
    print(i)

range(1, 11)            # 1 to 10
range(3, 0, -1)         # 3 2 1
```

## While loops

```python
count = 1
while count <= 3:       # repeat while true
    print(count)
    count = count + 1

while True:             # repeat forever...
    word = input("> ")
    if word == "quit":
        break           # ...until break
```

## If, elif, else

```python
if score >= 70:
    print("A")
elif score >= 50:
    print("B")
else:
    print("C")
```

`==` equal, `!=` not equal, `<` `>` `<=` `>=`, `and`, `or`, `not`, `in`

## Input

```python
name = input("Name? ")       # always text
age = int(input("Age? "))    # whole number
cost = float(input("Cost? "))  # decimal
```

## Dictionaries

```python
ages = {"Ama": 21, "Kofi": 19}
ages["Ama"]          # 21
ages["Esi"] = 20     # add or change
"Kofi" in ages       # True
for name, age in ages.items():
    print(name, age)
```

## Functions

```python
def add(a, b):
    return a + b

total = add(2, 3)    # 5
```

## Common mistakes

- **Missing colon** `:` at the end of `if`, `for`, `while` and `def` lines.
- **Indentation:** lines inside a loop, `if` or function need 4 spaces.
- `=` stores a value. `==` compares two values.
- **Text needs quotes:** `"Ama"`, not `Ama`.
- **Brackets and quotes come in pairs.**
- **Capitals matter:** `Print` is not `print`.
