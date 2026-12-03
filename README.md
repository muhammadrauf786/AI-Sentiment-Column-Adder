# AI Sentiment Column Adder

Adds sentiment scores to your feedback data — one new column, automatically.

## What it does

- Takes a dataframe of user feedback, tweets, or product reviews and automatically appends two new columns: `Sentiment_Score` (-1.0 to 1.0) and `Sentiment_Label` (Positive, Neutral, Negative), using an LLM

## Features

- **Batch processing:** Groups text into chunks (e.g. 50 reviews per prompt) to drastically reduce API costs versus row-by-row processing
- **Multilingual support:** Detects and scores sentiment across different languages without prior translation
- **Custom scale:** Define your own scoring rubric in a config file (e.g. 1–5 stars instead of -1 to 1)

## Tech Stack

- Python 3.9+ with Pandas
- `argparse` for the command-line interface
- `python-dotenv`, `openai`, `pandas`

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to a `.env` file
3. Run the adder on your dataframe — sentiment columns are appended in place

## License

MIT — see the LICENSE file.
