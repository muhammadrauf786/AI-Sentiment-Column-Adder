# AI Sentiment Column Adder: Sentiment Analysis for Pandas, Honest Limits

A command line sketch that sends a feedback or review column to a language model in batches of fifty and appends Sentiment_Score and Sentiment_Label columns to a CSV or JSON dataset.

Write-up with honest limits: https://muhammadrauf.com/ai-sentiment-column-adder-sentiment-analysis-pandas/

## Honest scope

- Credit: fifty reviews per prompt instead of row by row billing, temperature 0.1, JSON mode requested, sarcasm and multilingual text named in the prompt, original dataframe copied, two scoring rubrics.
- No key, provider failure, bad JSON and a missing results key all converge on an unlabelled 0.0 Neutral column under a success celebration, verified. No status column, failure count or loud exit.
- Alignment is assumed, not enforced. Verified, a dropped middle result shifts every later score onto the wrong review because padding assumes the gap is at the end and no row identifiers are sent or required back. Extra results crash the column assignment after billing, verified.
- Nothing validates model output. Verified, score 99 labelled Banana, contradictory score and label pairs, and a 4.7 stars score labelled Negative all pass. No range, type, label allowlist, consistency or neutral threshold rules.
- The promised config file custom scale does not exist. Two hardcoded rubrics only, and any unknown rubric value silently selects stars, verified.
- Missing values are sent as the literal words nan and None, empty strings and duplicates are billed, verified by capturing the batch. Long text is uncapped, no cache or dedup, batch size zero and negative crash, verified.
- Sarcasm and multilingual handling are single prompt sentences with no evaluation set, confidence, language or aspect output. Full review text travels to the provider with no privacy notice or redaction.
- Missing target column still writes an output file and celebrates, with no sentiment columns in it. Output can overwrite the input. Licence file was empty.
- The single test cannot import the module as committed, verified, and asserts only that columns exist under the neutral fallback.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Sentiment-Column-Adder.git
cd AI-Sentiment-Column-Adder
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.batch_manager reviews.csv --col Review --batch 50 --rubric standard --output sentiment_appended.csv
```

## Usage

Treat the appended columns as a draft measurement. Check for neutral heavy batches, validate score ranges and label consistency, and hand check a labelled sample, especially sarcasm and non English reviews, before charting trends.

## Testing

Syntax checks passed on all three Python files on 28 December 2026. Batch logic executed directly with pandas and stubbed dependencies covering no key neutral output, provider failure, bad JSON, missing results key, middle drop misalignment, longer results crash, unvalidated and inconsistent scores, stars float, string and dictionary results, batch size zero and negative, captured nan, None, numeric, empty and duplicate texts, unknown rubric, overwriting existing columns, empty frame, missing column, and test import failure. Existing test suite not run, pytest, the model library and dotenv are not installed. No live model called.

## Build order

1. Refuse to run without a key, label every failure in the data.
2. Send row identifiers, require them back, validate the exact set.
3. Validate score range, type, label allowlist and consistency.
4. Define neutral thresholds, store rubric, model and date.
5. Skip missing and empty text, dedupe before billing.
6. Cap text length, guard batch size, cache across runs.
7. Protect existing sentiment columns, save batch progress.
8. Hand label a sample, measure sarcasm and language accuracy.
9. Privacy notice and redaction for feedback text.
10. Fix the test import, test alignment and failure paths.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep failure behaviour explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
