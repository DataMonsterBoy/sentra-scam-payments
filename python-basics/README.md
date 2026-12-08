# Python basics

The course material for learning Python, from your first line of code to analysing the scam reports with pandas.

**On your laptop**, double-click `README.html` or any `.html` file to read it properly in your browser. The `.md` files look messy in Notepad.

## What's in each folder

| Folder | What's in it |
|---|---|
| `sheets/` | The exercise sheets, the cheat sheet, and `fraud_reports.csv` for sheets 4 to 6 |
| `notebooks/` | The Jupyter notebooks from each day of class |
| `projects/` | Bigger projects: the turtle race and Mini MoMo |
| `demos/` | Short programs to run and play with |
| `print/` | PDFs of the sheets, ready to print |

## How to run Python: IDLE

IDLE comes with Python. On Windows, search the Start menu for **IDLE**.

- **The shell** (the window that opens first): type a line, press Enter, and it runs straight away. Good for trying things.
- **A file**: File → New File, type your code, save it, then press **F5** to run it. Use this for anything longer than a few lines.

To copy code from a `.html` page, hover over a code box and click the copy button in its top-right corner.

## Errors are normal

Every programmer sees red error messages every day. Read the last line: it tells you what went wrong, and the line number tells you where. The usual causes are a typo, a missing bracket or quote mark, or a capital letter in the wrong place.

---

## Exercise sheets

Do them in order. Each exercise explains one idea, gives an example, then asks you to write your own code. Check your output against **You should see**.

| Sheet | Covers |
|---|---|
| [Cheat sheet](sheets/cheatsheet.md) | One page of Python to keep next to you |
| [Sheet 1: Recap](sheets/sheet1_recap.md) | Maths, types, strings, lists, loops, if |
| [Sheet 2: Input and dictionaries](sheets/sheet2_input_and_dictionaries.md) | Asking the user for input, storing things by name, counting |
| [Sheet 3: Functions](sheets/sheet3_functions.md) | Writing your own functions |
| [Sheet 4: Real data](sheets/sheet4_real_data.md) | Reading a CSV file of scam reports, counting, totals, cleaning messy data |
| [Sheet 5: Be the analyst](sheets/sheet5_questions.md) | Questions about the scam reports to answer yourself |
| [Sheet 6: pandas](sheets/sheet6_pandas.md) | pandas tools, questions in three levels (level 3 is filtering), and charts |
| [Sheet 7: Homework](sheets/sheet7_homework.md) | Group homework on `payments.csv`: fix the bugs, answer questions, clean the data |

**Sheets 4 to 6 need `fraud_reports.csv`.** Sheet 7 needs `payments.csv` from the Sentra data. Download it from the `sheets/` folder and save it in the same folder as your `.py` file or notebook.

## Notebooks from class

| Notebook | What we did |
|---|---|
| [Day 1](notebooks/day1_notebook.ipynb) | Data types, lists, loops and if, reading a million payments, drawing a spiral |
| [Day 2](notebooks/day2_notebook.ipynb) | Recap, input, functions, the talking computer |
| [Day 3](notebooks/day3_notebook.ipynb) | Reading the scam reports with the csv module, then a first look at pandas |

Open them in Jupyter, or click them on GitHub to read them. The file paths inside point to the teacher's laptop: change them to where the files are on yours.

## Projects

- [Turtle race](projects/turtle_race.md): build a racing game step by step, then add your own twist.
- [Mini MoMo](projects/mini_momo.md): build a tiny mobile money app with a scam check.

## Demos

| File | What it does |
|---|---|
| `demos/01_spiral.py` | Draws a spiral in the colours of the Ghana flag |
| `demos/02_ghana_flag.py` | Draws the flag of Ghana |
| `demos/03_million_payments.py` | Reads all 1.17 million Sentra payments in a few seconds. Change `zip_path` to where `sentra_data.zip` is on your laptop |
| `demos/04_mini_momo.py` | A tiny mobile money app with a scam check |
| `demos/05_talking_laptop.py` | Makes your laptop talk. Type something and it says it out loud |

To get a file: open it on GitHub, click the download button ("Download raw file"), then open it in IDLE and press F5.

## Printouts

The `print/` folder has PDFs of the sheets, ready to print: `0_cheatsheet`, `1_basics` (sheet 1), `2_next_steps` (sheets 2 and 3), `3_turtle_race`, `4_real_data` (sheets 4 and 5), `5_pandas` (sheet 6) and `6_homework` (sheet 7).
