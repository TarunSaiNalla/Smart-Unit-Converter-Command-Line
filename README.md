# Smart Unit Converter (Command Line)

A simple Python command-line application that converts length, weight, and temperature units. It validates user input and reports friendly errors instead of crashing.

## Features

- **Length:** km, m, cm, inch
- **Weight:** kg, g, lb
- **Temperature:** C, F, K
- Re-prompts when the entered value is not numeric.
- Handles unknown units and rejects temperatures below absolute zero.
- Supports repeated conversions until the user quits.
- Includes automated unit tests.

## Requirements

- Python 3.8 or later
- `pytest` to run the tests (optional; tests also use Python's built-in `unittest`)

## Run the program

From the project directory:

```bash
python converter.py
```

## Run the tests

Install pytest if needed:

```bash
python -m pip install pytest
```

Then run:

```bash
python -m pytest
```

Alternatively, use the built-in test runner:

```bash
python -m unittest discover -s tests -v
```

## Sample session

```text
=== Smart Unit Converter ===
1. Length (km, m, cm, inch)
2. Weight (kg, g, lb)
3. Temperature (C, F, K)
4. Quit
Choose a category (1-4): 3
Enter the value to convert: abc
Please enter a valid number (for example, 12 or 3.5).
Enter the value to convert: 100
Convert from unit: C
Convert to unit: F
100 C = 212 F
Would you like to convert again? (y/n): y

=== Smart Unit Converter ===
1. Length (km, m, cm, inch)
2. Weight (kg, g, lb)
3. Temperature (C, F, K)
4. Quit
Choose a category (1-4): 4
Thanks for using Smart Unit Converter!
```

## Project structure

```text
smart-unit-converter/
├── converter.py
├── README.md
└── tests/
    └── test_converter.py
```

## Publish to GitHub

1. Create a new **public** repository on GitHub named `smart-unit-converter`.
2. Extract this project folder and open a terminal inside it.
3. Run:

```bash
git init
git add converter.py tests/test_converter.py README.md
git commit -m "Add smart unit converter"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/smart-unit-converter.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.
