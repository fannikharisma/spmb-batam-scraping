# SPMB Batam Scraper

A Python-based utility to scrape student registration data from the [SPMB Batam](https://spmb-batam.id/) API.

## Features

- Fetches data from the SPMB Batam API (`/api/v1/info/pendaftar`).
- Automatically handles pagination to retrieve all available records.
- Filters results for "SD NEGERI 009 BATAM KOTA".
- Exports the extracted data into a CSV file (`pendaftar.csv`).

## Prerequisites

- Python 3.14 or later installed.
- `pip` package manager.

## Installation

1. Clone this repository (or download the files).
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Linux/macOS
   # .venv\Scripts\activate  # On Windows
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the scraper using the following command:

```bash
python scraper.py
```

The script will fetch the data and save it to `pendaftar.csv` in the current directory.

## License

This project is intended for personal use and data analysis purposes.
Created using Gemini-CLI model 3.1 flash lite
