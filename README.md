# 📈 Financial Sentiment Analysis System

An intelligent system that analyzes financial news to determine stock market sentiment using **FinBERT** — a transformer model trained specifically on financial text. It classifies articles as positive, negative, or neutral, generates trading signals, and visualizes results through an interactive dashboard.

---

## 🏗️ Architecture

```
┌──────────────┐      ┌───────────────────┐        ┌──────────────────┐     ┌─────────────┐
│    Data       │     │    Sentiment       │      │     Signal        │     │  Dashboard   │
│  Collection   │────▶│    Analysis        │────▶│   Generation      │────▶│ (Streamlit)  │
│  (NewsAPI)    │     │   (FinBERT)        │      │  BUY/SELL/HOLD    │     │              │
└──────────────┘     └───────────────────┘        └──────────────────┘     └─────────────┘
```

The system follows a modular pipeline:

1. **Data Collection** — Fetches financial news via NewsAPI (or uses built-in sample data)
2. **Preprocessing** — Cleans, deduplicates, and formats article text
3. **Sentiment Analysis** — Classifies each article using FinBERT with confidence scores
4. **Aggregation** — Computes weighted-average sentiment across all articles
5. **Signal Generation** — Produces BUY / SELL / HOLD trading signals
6. **Visualization** — Interactive Streamlit dashboard with charts and metrics

---

## 📂 Project Structure

```
sentimental-analysis/
├── config.py               # Configuration, thresholds, sample data
├── data_collector.py        # NewsAPI data collection + fallback
├── sentiment_analyzer.py    # FinBERT sentiment engine
├── signal_generator.py      # Aggregation + trading signal logic
├── dashboard.py             # Streamlit visualization dashboard
├── main.py                  # CLI pipeline entry point
├── requirements.txt         # Python dependencies
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

```bash
# 1. Navigate to the project directory
cd "sentimental anaysis"

# 2. Install dependencies
pip install -r requirements.txt
```

> **Note:** FinBERT (~500 MB) downloads automatically on first run. No GPU required — it runs on CPU as well.

### Running the CLI Pipeline

```bash
python main.py
```

This runs the full pipeline and prints a formatted report to the terminal:

```
╔══════════════════════════════════════════════════╗
║        FINANCIAL SENTIMENT ANALYSIS REPORT       ║
╠══════════════════════════════════════════════════╣
║  Articles Analyzed :  15                         ║
║  Positive          :  9                          ║
║  Negative          :  6                          ║
╠══════════════════════════════════════════════════╣
║  Aggregate Score   :  +0.1246                    ║
║  Trading Signal    :  🟡 HOLD                    ║
╚══════════════════════════════════════════════════╝
```

### Launching the Dashboard

```bash
python -m streamlit run dashboard.py
```

Opens an interactive dashboard at `http://localhost:8501` with:

- **Trading Signal Card** — BUY / SELL / HOLD with aggregate score
- **Sentiment Distribution** — Pie chart of positive / negative / neutral
- **Scores by Article** — Horizontal bar chart of per-article sentiment
- **Sentiment Over Time** — Timeline scatter plot
- **Article Details** — Individual cards with source, label, confidence
- **Performance Metrics** — Latency, throughput, thresholds

---

## 🔧 Configuration

All settings are in `config.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| `NEWS_API_KEY` | `""` (empty) | Your [NewsAPI](https://newsapi.org/) key for live data |
| `FINBERT_MODEL` | `ProsusAI/finbert` | Hugging Face model identifier |
| `USE_FINBERT` | `True` | Set `False` to use TextBlob fallback |
| `BUY_THRESHOLD` | `0.15` | Aggregate score above this → BUY |
| `SELL_THRESHOLD` | `-0.15` | Aggregate score below this → SELL |
| `MAX_ARTICLES` | `50` | Max articles to fetch from NewsAPI |

### Using Live Data

1. Get a free API key from [newsapi.org](https://newsapi.org/)
2. Set it in `config.py`:
   ```python
   NEWS_API_KEY = "your_api_key_here"
   ```
3. Run the pipeline — it will fetch real financial news automatically

---

## 🧠 Models

### FinBERT (Primary)

- **Model**: [ProsusAI/finbert](https://huggingface.co/ProsusAI/finbert)
- **Training**: Pre-trained on financial text corpus
- **Labels**: `positive`, `negative`, `neutral`
- **Strengths**: Understands finance-specific language and context

### TextBlob (Fallback)

- Lightweight, rule-based sentiment analysis
- No model download required
- Automatically used if FinBERT fails to load

---

## 📊 Signal Generation

Trading signals are generated from confidence-weighted sentiment aggregation:

| Condition | Signal |
|-----------|--------|
| Aggregate Score ≥ +0.15 | 🟢 **BUY** |
| Aggregate Score ≤ -0.15 | 🔴 **SELL** |
| Between -0.15 and +0.15 | 🟡 **HOLD** |

Each article's sentiment score is weighted by its confidence value before averaging.

---

## 📈 Performance Metrics

The system tracks:

- **Sentiment Accuracy** — via FinBERT confidence scores
- **Processing Latency** — time per article and total pipeline time
- **Throughput** — articles processed per second
- **Aggregation Latency** — signal generation time

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Sentiment Model | FinBERT (Hugging Face Transformers) |
| Deep Learning | PyTorch |
| Data Collection | NewsAPI + Requests |
| Visualization | Streamlit + Plotly |
| Data Processing | Pandas + NumPy |
| Fallback NLP | TextBlob |

---

## 📄 License

This project is for educational and research purposes.
