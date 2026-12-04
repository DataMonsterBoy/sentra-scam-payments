# Project: build your own Mini MoMo

Build it step by step. Get each step working before you start the next one. `demos/04_mini_momo.py` is one finished version, but try not to look until you're stuck.

1. **Balance.** Make a `balance` variable and print it nicely.
2. **Send money.** Ask who to send to and how much. Take it off the balance and print a receipt.
3. **Not enough money.** If the amount is bigger than the balance, say so and don't send it.
4. **Menu.** Use a `while True:` loop to show "1. Check balance, 2. Send money, 3. Exit" until the user picks 3.
5. **Scam check.** Show a warning if the amount is GHS 5,000 or more. Ask "Are you sure?" and cancel if they say no.
6. **New payees.** Keep a list of names you've paid. Warn if the name is new and the amount is GHS 1,000 or more.
7. **Statement.** Save every payment to a file. When the app starts, read the file so it remembers who you've paid.

**Ideas for more:** a PIN to log in, a daily limit, a "show my statement" option, your own scam rules. Look at the Sentra data for ideas: what do scam payments have in common?
