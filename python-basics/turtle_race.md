# Project: Turtle race

Build a game where five turtles race across the screen and you bet cedis on the winner. Then add your own twist.

## How this works

- **Type everything yourself.** Don't copy and paste. You learn far more from typing and fixing your own mistakes.
- Each step tells you **what to build** and shows you any **new tools** with a small example. The example is never the answer, so you have to work out how to use it.
- Stuck? Read the **Think about it** questions first, then talk to your group, then open the hints one at a time.
- Build everything in **one file**. In IDLE: File → New File, save it as `race.py`, and press **F5** to run it after every step.
- Keep `turtle.done()` as the **last line** of your file. It keeps the window open.

## The turtle screen

`turtle.setup(800, 500)` makes a window 800 wide and 500 tall. Positions are `(x, y)`:

- `(0, 0)` is the **middle** of the window.
- `x` goes from -400 on the **left** to 400 on the **right**.
- `y` goes from -250 at the **bottom** to 250 at the **top**.

Our race starts at `x = -300` and finishes at `x = 300`.

---

## Step 1: One turtle on the start line

**Build:** a red turtle (shaped like a turtle) standing on the start line, at `(-300, 0)`.

**New tools:**

```python
import turtle

turtle.setup(800, 500)        # make the window
bob = turtle.Turtle()         # make a new turtle called bob
bob.shape("turtle")           # make it look like a turtle
bob.color("blue")             # make it blue
bob.penup()                   # lift the pen, so it doesn't draw when it moves
bob.goto(200, 100)            # move to x = 200, y = 100

turtle.done()
```

**Think about it:** what happens if you leave out `penup()`? Try it and see.

**You should see:** one red turtle on the left of the window, halfway up.

---

## Step 2: The finish line

**Build:** a straight line from `(300, 200)` down to `(300, -200)`.

Use a **second** turtle to draw it. Call it `pen`. You don't need any new tools.

**Think about it:**
- A new turtle starts in the middle, at `(0, 0)`, with its pen down. How do you get it to the top of the finish line **without** drawing a line on the way?
- How do you make it draw from there to the bottom?
- `pen.hideturtle()` hides the pen's arrow. Where should it go?

<details><summary>Hint 1</summary>
Lift the pen, go to the top of the line, put the pen down, then go to the bottom of the line.
</details>

<details><summary>Hint 2</summary>
<code>pen.penup()</code>, then <code>pen.goto(300, 200)</code>, then <code>pen.pendown()</code>, then one more <code>goto</code>.
</details>

**You should see:** your red turtle on the left and a black line on the right.

---

## Step 3: Make it move

**Build:** make your red turtle jump forward a random distance (between 1 and 10) again and again, until it reaches the finish line. Then print `Finished!`.

**New tools:**

```python
import random

dice = random.randint(1, 6)   # a random whole number from 1 to 6
print(dice)

bob.forward(50)               # move bob forward 50 steps
print(bob.xcor())             # bob's x position right now
```

`import random` goes at the **top** of your file, next to `import turtle`.

**Think about it:**
- You don't know how many jumps it will take. Do you need a `for` loop or a `while` loop?
- What should the loop check each time? (Where is the finish line?)

<details><summary>Hint 1</summary>
Use a <code>while</code> loop that keeps going while the turtle's x position is less than 300.
</details>

<details><summary>Hint 2</summary>
Inside the loop, move forward by <code>random.randint(1, 10)</code>.
</details>

**You should see:** the turtle shuffles across to the finish line, then `Finished!` appears in the shell.

---

## Step 4: Five racers

**Build:** five turtles on the start line, coloured red, gold, green, blue and purple, one above the other. Their `y` positions are 120, 60, 0, -60 and -120.

Replace your single red turtle and the step 3 loop. We'll make them race in step 5.

**New tools:** nothing new. You need a list, a `for` loop and `.append()` from sheet 1.

**Think about it:**
- You need 5 turtles. You could write the same 5 lines 5 times, but what's a better way?
- You'll need all 5 turtles again later, to make them race. Where can you keep them?
- The `y` position goes down by 60 each time. How can a loop change a number each time round?

<details><summary>Hint 1</summary>
Make a list of the five colours. Loop over it, and make one turtle each time round the loop.
</details>

<details><summary>Hint 2</summary>
Before the loop, make an empty list: <code>racers = []</code>. Inside the loop, add each new turtle with <code>racers.append(...)</code>.
</details>

<details><summary>Hint 3</summary>
Before the loop, set <code>y = 120</code>. At the end of the loop, set <code>y = y - 60</code>.
</details>

**You should see:** five coloured turtles lined up on the left. Check with `print(len(racers))`, which should print `5`.

---

## Step 5: The race

**Build:** in each round, every turtle moves forward a random amount. The first turtle to reach `x = 300` wins. Print the winner, for example `The winner is green!`.

**New tools:**

```python
winner = None          # None means "nothing yet"
if winner is None:
    print("No winner yet")

for number in [3, 8, 12, 5]:
    if number > 10:
        print(f"Found {number}")
        break          # stop the for loop straight away
```

`racer.pencolor()` gives you a turtle's colour as text, like `"green"`.

**Think about it:**
- You need two loops: one for the **rounds**, and one for **each turtle** in a round. Which one goes inside the other?
- How does the program remember who won?
- When should the race stop?

<details><summary>Hint 1</summary>
The outer loop is <code>while winner is None:</code>. The inner loop goes through your list of racers.
</details>

<details><summary>Hint 2</summary>
Inside the inner loop: move the turtle, then check if its x position is 300 or more. If it is, set <code>winner</code> to that turtle and <code>break</code>.
</details>

**You should see:** all five turtles race, and the shell prints the winner's colour. Run it a few times. Does a different turtle win?

---

## Step 6: Show the winner on screen

**Build:** write the winner on the screen, in big letters at the top, for example `green wins!`.

**New tools:**

```python
bob.write("Hello!", align="center", font=("Arial", 24, "bold"))
```

`write` puts text on the screen where the turtle is standing.

**Think about it:**
- Which turtle should do the writing? (Not one of the racers.)
- Where should it be standing first? Try `(0, 200)`.
- Is its pen up or down? What happens if it's down when it moves?

**You should see:** the winner's colour in big letters at the top of the window.

---

## Step 7: Place a bet

**Build:** before the race starts, ask the player which turtle will win. If they type something that isn't one of the colours, keep asking. After the race, tell them if they won the bet.

**New tools:** nothing new. You need `input`, `in`, `while` and `if`.

**Think about it:**
- Where in your file should the question go? Before or after the race?
- How can you check whether what they typed is one of the colours?
- How do you keep asking until the answer is OK?

<details><summary>Hint 1</summary>
<code>while bet not in colours:</code> keeps going until the answer is one of the colours.
</details>

**You should see:**

```
Which turtle will win? ['red', 'gold', 'green', 'blue', 'purple']: pink
Please type one of the colours: gold
```

Then the race runs, and the shell says whether you won.

---

## Step 8: Money and more races

**Build:**
1. The player starts with 100 cedis.
2. Before each race, ask which turtle **and** how much they bet. The bet must be between 1 and the money they have.
3. If their turtle wins, they get **4 times** their bet. If it loses, they lose their bet. Print their money.
4. Ask `Race again? (yes/no)`. Keep racing until they say no or run out of money.
5. At the end, print how much money they finish with.

**Think about it:**
- What has to happen to the turtles before every new race?
- The winner message from the last race is still on the screen. `bob.clear()` deletes everything a turtle has drawn or written. But if you clear the turtle that drew the finish line, the line disappears too. How can you avoid that?
- With 5 turtles, you'd expect to win about 1 race in 5. If you win, you get 4 times your bet. Is the game fair? Would you change it?

<details><summary>Hint 1</summary>
Put the whole betting and racing part inside a <code>while</code> loop.
</details>

<details><summary>Hint 2</summary>
Before each race, loop through the racers and send each one back to <code>x = -300</code> at its own <code>y</code>.
</details>

<details><summary>Hint 3</summary>
Make a third turtle just for writing messages. Then you can clear it without losing the finish line.
</details>

**You should see something like:**

```
You have 100 cedis.
Which turtle will win? ['red', 'gold', 'green', 'blue', 'purple']: red
How many cedis do you bet? (1 to 100): 30
You won! You now have 220 cedis.
Race again? (yes/no): no
Game over. You finish with 220 cedis.
```

---

## Your twist

Your game works. Now make it yours. Pick ideas from this list, or invent your own:

- **Names.** Give each turtle a name, like "Kofi the Quick". (Hint: a dictionary from colour to name.)
- **Scoreboard.** Count how many races each turtle has won, and print the table after every race. (Hint: a dictionary from colour to wins.)
- **Countdown.** Show 3, 2, 1, GO! on the screen before the race. (Hint: `import time` and `time.sleep(1)` waits one second.)
- **Lanes.** Draw a line between each lane.
- **Background.** `turtle.bgcolor("lightgreen")` changes the background colour.
- **Bigger turtles.** `racer.shapesize(2)` makes a turtle twice as big.
- **Podium.** Show 1st, 2nd and 3rd place, not just the winner.
- **Power-ups.** Sometimes a turtle gets a lucky boost and jumps forward 30.
- **Fair odds.** Change the payout to depend on how often each turtle has won before.
- **Photo finish.** What if two turtles cross the line in the same round? Make it fair.
- **More racers.** Let the player choose how many turtles race.

Wanting to add something you don't know how to do yet is normal. Ask your group, search online or ask an AI, then test what you find. Make sure you understand every line you add.
