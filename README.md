# Tool Check Top Google Play Games

This tool scrapes the Google Play Store to get a list of the top free games for a specified country and language.

## Prerequisites

- Python 3.6+
- pip

## Installation

1.  Clone this repository or download the source code.
2.  Open a terminal or command prompt in the project directory.
3.  Install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the main script from your terminal:

```bash
python main.py
```

You will be prompted to enter a country code (e.g., `us`, `vn`) and a language code (e.g., `en`, `vi`).

The script will print a table of the top free games and also save the list to a `top_games.csv` file in the same directory.

## Disclaimer

This is a web scraping tool and its functionality depends on the structure of the Google Play Store website. If Google changes their website's HTML structure, this tool may stop working. The selectors in `main.py` would need to be updated to fix it.
