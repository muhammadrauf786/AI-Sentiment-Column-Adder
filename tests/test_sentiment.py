import sys
import pandas as pd
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from batch_manager import add_sentiment_columns

def test_sentiment_columns_appended():
    df = pd.DataFrame({
        "Review": ["I love this product", "This was terrible"]
    })
    
    # Run with default rubrics under fallback/mock environments
    res = add_sentiment_columns(df, "Review", batch_size=10)
    
    assert "Sentiment_Score" in res.columns
    assert "Sentiment_Label" in res.columns
    assert len(res) == 2
