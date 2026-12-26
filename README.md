# Movie Review Sentiment Analysis (NLP)

Binary sentiment classification and polarity analysis of movie reviews built during B.Tech Artificial Intelligence coursework at **Helwan International Technological University (HITU)**.

## Project Structure

```text
movie-review-sentiment-analysis/
├── notebooks/
│   └── IMDb_Sentiment_Analysis.ipynb         # Colab notebook (50k IMDb movie reviews)
├── src/
│   └── sentiment_analysis_textblob.py        # Polarity & subjectivity analysis script (TextBlob)
├── docs/
│   ├── IMDb_Sentiment_Analysis_Colab.pdf     # Exported Colab notebook report
│   └── Sentiment_Analysis_TextBlob_Report.docx
├── requirements.txt
└── .gitignore
```

## Components

1. **IMDb 50K Reviews Notebook (`notebooks/IMDb_Sentiment_Analysis.ipynb`)**
   - Uses the Kaggle **IMDb Dataset of 50K Movie Reviews**: <https://www.kaggle.com/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews>
   - Performs exploratory analysis, class-balance visualization (`seaborn`), text cleaning/preprocessing (`re`, `nltk`), and tokenization.

2. **TextBlob Polarity Analysis (`src/sentiment_analysis_textblob.py`)**
   - Scans `txt_sentoken/pos` and `txt_sentoken/neg` review folders (from the Cornell Movie Review `review_polarity` corpus).
   - Computes per-review polarity and subjectivity scores and prints positive/negative average polarity summaries.

## Quickstart

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
python src/sentiment_analysis_textblob.py
```

> **Note:** Raw datasets (`*.csv`, `txt_sentoken/`, `*.tar.gz`) are excluded via `.gitignore` to keep the repository lightweight.
