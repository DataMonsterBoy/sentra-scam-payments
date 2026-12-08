# Sentra Bank Ghana: scam payments project

## The situation

You're an intern at **Sentra Bank Ghana**. Some customers are being tricked into sending money to scammers themselves. This is known as authorised push payment (APP) fraud.

The **Head of Product** and the **Head of Data** are **not happy with how the bank catches scams today**. They think it misses most of them. They want to do better, but they don't yet know exactly what "better" looks like.

They're away at a conference for a week. When they get back, they want a first conversation with you about the data and what could be done. **Your job is to prepare for that conversation.**

**The remit is deliberately open.** There's no single right answer, and you aren't expected to do everything. A few things done well, with evidence, beat many things done thinly.

This is synthetic data built for the exercise. Treat it as if it were the bank's real data. If something looks odd, note it as a question for the data team and move on.

All people, businesses, accounts and events in the data are invented. Any resemblance to real people or businesses is coincidental.

## How the bank catches scams today

- **Warning screen:** some payments show the customer a scam warning before they confirm. A fixed rule decides which payments get one. The screen was redesigned in the second half of 2025.
- **Fraud team reviews:** the fraud operations team reviews some payments a few days after they've been made.
- **Customer reports:** otherwise, the bank only finds out when a customer (or their family) reports a scam through the call centre, a branch or the app. By then the money has usually gone.

There's no fraud model or scoring today.

## Directions you could take

Pick one or more, and follow what you find.

1. **Understand the data.** Get a solid grasp of what's there, then dig into the parts you think matter most to the bank.
2. **Build something that catches scams.** This could be a model, or simple rules with no machine learning at all. Either way, show how you know it's better than what the bank does today.
3. **Think about putting it live.** How could your idea work in practice, and what would get in the way?

## What to bring to the conversation

A short group presentation:

- **What you found**, and any proofs of concept, with the evidence behind them.
- **What you'd suggest next.**
- **What we don't know that matters:** *"We don't know X. It matters because Y. To find out we'd need Z."*
- **Both people in the room:**
  - The Head of Product cares about customer friction, losses and complaints.
  - The Head of Data cares about what's feasible, how good the data and labels are, and what's missing.
- **How you used AI:** where it helped, and how you checked what it told you.

## About the bank

- **Size and reach:** a retail bank with about 10,000 customers, mostly in Greater Accra and Ashanti.
- **Products:** current and savings accounts for individuals, and business current accounts for small businesses.
- **How customers pay:** the mobile app, internet banking, USSD (dial codes that work on any phone) and branches.
- **Where money goes:** to bank accounts, at Sentra or other banks, and to mobile money wallets (MTN MoMo, Telecel Cash, AT Money).
- **Name check:** before a transfer is confirmed, the customer sees the name registered on the receiving account.
- **Awareness:** we ran a scam awareness campaign for customers in 2025.

## What you get

| File | What it is |
|---|---|
| `sentra_data.zip` | Seven CSV files: customers, accounts, payees, payments, sessions, scam reports, and the links between reports and payments |
| `data_catalogue.md` | What each file and column means, and how the files join |
| `slides/` | The first lecture, as PowerPoint and PDF |
| `python-basics/` | The Python course: exercise sheets, class notebooks, projects, demos and printable PDFs. Start with its README |
| `homework/` | Homework to do in groups, with a PDF to print |
| `setup.pdf` | Laptop setup, step by step with screenshots |
| `colab_getting_started.ipynb` | A starter notebook for Google Colab, which runs in the browser with nothing to install. [Open it in Colab](https://colab.research.google.com/github/DataMonsterBoy/sentra-scam-payments/blob/main/colab_getting_started.ipynb) |

Unzip `sentra_data.zip` to get a `data/` folder of CSVs. It's about 40 MB zipped and 190 MB unzipped, and works in pandas on a normal laptop. There's no "is fraud" column: deciding what counts as fraud is part of the job.

## Getting set up (Windows)

There's also a step-by-step guide with screenshots: [setup.pdf](setup.pdf).

1. **Install Python** from [python.org](https://www.python.org/downloads/). Tick "Add python.exe to PATH" during install.
2. **Install Git for Windows** from [git-scm.com](https://git-scm.com/download/win). The default options are fine.
3. **Clone this repo.** Open Git Bash and run:
   ```
   git clone https://github.com/DataMonsterBoy/sentra-scam-payments
   cd sentra-scam-payments
   ```
4. **Unzip the data.** Right-click `sentra_data.zip`, choose Extract All, and set the destination to the `sentra-scam-payments` folder itself, so you get `sentra-scam-payments/data/`. The default adds an extra `sentra_data` folder.
5. **Install Jupyter and pandas:** `py -m pip install jupyter pandas`
6. **Start Jupyter** from the `sentra-scam-payments` folder: `py -m jupyter notebook`. It opens in your browser.
7. **Create a notebook and run:**
   ```python
   import pandas as pd
   payments = pd.read_csv("data/payments.csv")
   payments.head()
   ```

If `py` isn't found, try `python` instead. On a Mac, use `python3`.

## If your laptop struggles

`payments.csv` is the big file. If it won't load, read a fraction of it in chunks. Keep every payment you think is a scam, plus a random sample of the rest:

```python
FRAC = 0.05  # share of other payments to keep
scam_ids = set()  # fill with the payment IDs you count as scams

parts = []
for chunk in pd.read_csv("data/payments.csv", chunksize=100_000):
    is_scam = chunk["payment_id"].isin(scam_ids)
    parts.append(chunk[is_scam])
    parts.append(chunk[~is_scam].sample(frac=FRAC, random_state=42))
payments = pd.concat(parts)
```

- **Load fewer columns** with `usecols=[...]` if you don't need them all.
- **The sample changes the scam rate.** Each sampled non-scam payment stands for `1 / FRAC` real ones, so scale counts back up.
- **Sample accounts, not rows,** if you need each customer's full payment history.

## Practicalities

- **Groups:** about 5 people.
- **Time:** one week.
- **Levels:** everyone starts somewhere. New to coding? Learn enough pandas to find a few things worth presenting. More experienced? Go deeper, or build a model, but check it answers what the bank actually needs.
