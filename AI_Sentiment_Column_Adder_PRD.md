# Product Requirements Document (PRD)

**Project Title:** Day 070 - AI Sentiment Column Adder
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** Marketing Researchers, Analysts.

## 1. Executive Summary & Objective
The "AI Sentiment Column Adder" is a Pandas utility that takes a dataframe containing user feedback, tweets, or product reviews, and automatically appends a new column called `Sentiment_Score` (-1.0 to 1.0) and `Sentiment_Label` (Positive, Neutral, Negative) using an LLM.

## 2. Core Features & Capabilities
- **Batch Processing:** Groups text into chunks (e.g., 50 reviews per prompt) to drastically reduce OpenAI API costs compared to processing row-by-row.
- **Multilingual Support:** Can detect and score sentiment across different languages seamlessly without needing prior translation.
- **Custom Scale:** Allows the user to define the scoring rubric in a config file (e.g., 1-5 stars instead of -1 to 1).

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Pandas `.map()` with batching.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_070_AI_Sentiment_Column_Adder/
├── Day_070_AI_Sentiment_Column_Adder_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── batch_manager.py
│   └── sentiment_ai.py
└── tests/
    ├── __init__.py
    └── test_sentiment.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Marketing Analytics" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init Sentiment Column Adder`.
  - **Commit 2:** Message: `Add batching logic to save API costs`.
  - **Commit 3:** Message: `Add multilingual prompt support`.

## 5. Security & Edge Cases
- **Sarcasm Detection:** Standard sentiment models struggle with sarcasm ("Oh great, another delay"). The prompt must explicitly instruct the LLM to watch for sarcastic tone markers.
