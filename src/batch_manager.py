"""
Day 070 - AI Sentiment Column Adder
src/batch_manager.py

Coordinates DataFrame chunking and appends sentiment metrics.
CLI entry point.
"""

import sys
import argparse
import pandas as pd
from pathlib import Path

from .sentiment_ai import evaluate_sentiment_batch

def add_sentiment_columns(df: pd.DataFrame, target_col: str, batch_size: int = 50, rubric: str = "standard") -> pd.DataFrame:
    """Chunks the DataFrame and applies batch sentiment classification."""
    df = df.copy()
    if target_col not in df.columns:
        print(f"❌ Column '{target_col}' not in dataset.")
        return df
        
    scores = []
    labels = []
    
    # Batch processing
    for i in range(0, len(df), batch_size):
        chunk = df.iloc[i : i + batch_size]
        texts = chunk[target_col].astype(str).tolist()
        
        print(f"🧠 Scoring batch: rows {i} to {i + len(chunk)}...")
        results = evaluate_sentiment_batch(texts, rubric)
        
        # Ensure returned length matches batch request
        if len(results) != len(texts):
            # Fallback to pad missing slots
            results += [{"score": 0.0, "label": "Neutral"}] * (len(texts) - len(results))
            
        for item in results:
            scores.append(item.get("score", 0.0))
            labels.append(item.get("label", "Neutral"))
            
    df["Sentiment_Score"] = scores
    df["Sentiment_Label"] = labels
    return df

def main():
    parser = argparse.ArgumentParser(description="AI Sentiment Column Adder")
    parser.add_argument("file", type=Path, help="CSV/JSON dataset path.")
    parser.add_argument("--col", "-c", required=True, help="Column name containing reviews or text feedback.")
    parser.add_argument("--batch", "-b", type=int, default=50, help="Batch processing chunk size.")
    parser.add_argument("--rubric", "-r", choices=["standard", "stars"], default="standard", help="Scoring scale rubric.")
    parser.add_argument("--output", "-o", type=Path, default=Path("sentiment_appended.csv"), help="Output CSV dataset.")
    
    args = parser.parse_args()
    
    if not args.file.exists():
        print(f"❌ File not found at {args.file}")
        sys.exit(1)
        
    df = pd.read_csv(args.file) if args.file.suffix.lower() == ".csv" else pd.read_json(args.file)
    
    print(f"⚙️ Running sentiment batch analysis on '{args.col}' using '{args.rubric}' scale...")
    result_df = add_sentiment_columns(df, args.col, args.batch, args.rubric)
    
    result_df.to_csv(args.output, index=False)
    print(f"🎉 Process completed successfully! Saved to: {args.output}")

if __name__ == "__main__":
    main()
