"""
Data Collection Module
Fetches financial news articles from NewsAPI or returns sample data for demo.
Supports date range filtering and smart query expansion.
"""

import requests
from datetime import datetime, timedelta
from config import (
    NEWS_API_KEY,
    NEWS_API_URL,
    DEFAULT_QUERY,
    MAX_ARTICLES,
    LANGUAGE,
    SORT_BY,
    SAMPLE_ARTICLES,
)
from query_generator import SmartQueryGenerator


# ── Date range presets ────────────────────────────────────────────────
DATE_RANGE_PRESETS = {
    "Past 24 Hours": 1,
    "Past Week": 7,
    "Past 2 Weeks": 14,
    "Past Month": 30,
    "Past 3 Months": 90,
    "Past Year": 365,
}


class NewsCollector:
    """Collects financial news articles from NewsAPI or sample data."""

    def __init__(self, api_key: str = NEWS_API_KEY):
        self.api_key = api_key
        self.use_live = bool(api_key and api_key.strip())
        self.query_gen = SmartQueryGenerator()

    def fetch_articles(
        self,
        query: str = DEFAULT_QUERY,
        max_articles: int = MAX_ARTICLES,
        days_back: int = 7,
        smart_query: bool = True,
    ) -> tuple[list[dict], dict | None]:
        """
        Fetch articles — live from NewsAPI if key is set, otherwise sample data.

        Args:
            query: Raw user search query
            max_articles: Maximum number of articles to fetch
            days_back: How many days back to search
            smart_query: Whether to expand the query using SmartQueryGenerator

        Returns:
            Tuple of (articles_list, query_info_dict_or_None)
        """
        query_info = None

        if smart_query:
            query_info = self.query_gen.generate(query)
            search_query = query_info["optimized"]
        else:
            search_query = query

        if self.use_live:
            articles = self._fetch_live(search_query, max_articles, days_back)
            return articles, query_info
        else:
            print("ℹ  No API key configured — using built-in sample data.\n")
            return self._get_sample_data(days_back), query_info

    # ── Private helpers ───────────────────────────────────────────────

    def _fetch_live(self, query: str, max_articles: int, days_back: int) -> list[dict]:
        """Fetch articles from NewsAPI."""
        from_date = (datetime.now() - timedelta(days=days_back)).strftime("%Y-%m-%d")
        to_date = datetime.now().strftime("%Y-%m-%d")

        params = {
            "q": query,
            "from": from_date,
            "to": to_date,
            "language": LANGUAGE,
            "sortBy": SORT_BY,
            "pageSize": min(max_articles, 100),
            "apiKey": self.api_key,
        }

        try:
            response = requests.get(NEWS_API_URL, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()

            articles = []
            for item in data.get("articles", []):
                title = (item.get("title") or "").strip()
                description = (item.get("description") or "").strip()
                if title and title != "[Removed]":
                    articles.append({
                        "title": title,
                        "description": description,
                        "source": item.get("source", {}).get("name", "Unknown"),
                        "publishedAt": item.get("publishedAt", ""),
                    })

            print(f"✓  Fetched {len(articles)} articles from NewsAPI (past {days_back} days).\n")
            return articles

        except requests.RequestException as e:
            print(f"⚠  NewsAPI request failed: {e}")
            print("   Falling back to sample data.\n")
            return self._get_sample_data(days_back)

    @staticmethod
    def _get_sample_data(days_back: int = 365) -> list[dict]:
        """Return built-in sample financial articles, filtered by date range."""
        cutoff = datetime.now() - timedelta(days=days_back)
        filtered = []
        for article in SAMPLE_ARTICLES:
            pub = article.get("publishedAt", "")
            try:
                dt = datetime.fromisoformat(pub.replace("Z", "+00:00")).replace(tzinfo=None)
                if dt >= cutoff:
                    filtered.append(article.copy())
            except (ValueError, TypeError):
                filtered.append(article.copy())
        return filtered if filtered else SAMPLE_ARTICLES.copy()


# ── Quick test ────────────────────────────────────────────────────────
if __name__ == "__main__":
    collector = NewsCollector()
    articles, q_info = collector.fetch_articles("tesla stocks", days_back=30)
    if q_info:
        print(f"  Query:     {q_info['original']}")
        print(f"  Optimized: {q_info['optimized']}")
        print(f"  Entities:  {q_info['entities']}")
        print(f"  Strategy:  {q_info['strategy']}")
        print()
    for i, a in enumerate(articles, 1):
        print(f"{i:>2}. [{a['source']}] {a['title']}")
