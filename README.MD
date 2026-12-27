# Currency Converter

A command-line app that converts an amount between two currencies using live exchange rates from the [Frankfurter API](https://api.frankfurter.dev). No API key is needed.

## Features

- Converts between any currency pair supported by Frankfurter
- Caches each fetched rate locally with a timestamp, so repeat conversions are fast
- Works offline: if the network is down, it falls back to the last saved rate and shows the date it was fetched
- Validates input: bad currency codes, non-numbers, zero, negatives, `nan` and `inf` are all rejected with a clear message
- Type `q` at any prompt to go back to the menu
- Keeps a history of your conversions

## Setup

Requires Python 3 (developed on 3.13).

1. Clone the repository and open the project folder.
2. Install the dependency:

```
pip install -r requirements.txt
```

## How to run

```
python main.py
```

Then choose an option from the menu.

## Project structure

```
currency-converter/
├── main.py            # API requests, caching, input handling and menu
├── history.py         # Saving, loading and displaying conversion history
├── requirements.txt   # Dependencies
└── .gitignore         # Keeps api_cache.json, history.json and __pycache__/ out of Git
```

`api_cache.json` and `history.json` are created automatically on first use.

## How it works

1. You enter a base currency, a quote currency and an amount.
2. The app looks for the pair (for example `USD/NOK`) in `api_cache.json`. If the saved rate is less than 6 hours old, it uses it and makes no network request.
3. Otherwise it fetches the current rate from the API, saves it with a timestamp, and uses it.
4. If the fetch fails and an older rate for that pair is saved, the app uses the old rate and warns you with the date it was fetched.
5. The result is `amount × rate`, printed to two decimal places.
6. Each successful conversion is appended to `history.json`.

## Example session

```
Menu
1. Convert currency
2. Show history
3. Quit
Please choose an option between 1-3: 1
Enter the base currency (q to go back): usd
Enter the quote currency (q to go back): nok
Enter the amount (q to go back): 100
100.0 USD is 995.09 NOK
Menu
1. Convert currency
2. Show history
3. Quit
Please choose an option between 1-3: 2
2026-12-27 21:22 | 100.0 NOK -> 9.40 EUR
2026-12-27 22:48 | 90.0 EUR -> 125.08 SGD
2026-12-27 23:11 | 100.0 USD -> 995.09 NOK
Menu
1. Convert currency
2. Show history
3. Quit
Please choose an option between 1-3: 3
Goodbye
```

## Ideas for later

- Add `pytest` tests for `convert()` and `is_expired()`
- Handle a corrupted entry inside an otherwise valid cache file
- Use `decimal.Decimal` instead of floats for exact money math
- Let the user list the supported currency codes