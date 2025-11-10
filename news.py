import streamlit as st
import requests
from datetime import datetime, timedelta

# -------------------------------
# CONFIGURATION
# -------------------------------
st.set_page_config(page_title="🗞️ News Mania - 15 Day Edition", layout="wide")

# 🔑 Your NewsAPI key
API_KEY = "a9ce17e643a74323b5587c71098ba863"

BASE_URL = "https://newsapi.org/v2/everything"

# -------------------------------
# STREAMLIT UI
# -------------------------------
st.title("🗞️ News Mania")
st.caption("Get the latest headlines and stories from the last 15 days 🗓️")

# Sidebar filters
st.sidebar.header("🧭 Filters")

keyword = st.sidebar.text_input("🔍 Enter keyword (e.g., technology, sports, politics)", "India")

language = st.sidebar.selectbox(
    "🌐 Language",
    ("en", "hi", "fr", "de", "es"),
    format_func=lambda x: {
        "en": "English",
        "hi": "Hindi",
        "fr": "French",
        "de": "German",
        "es": "Spanish"
    }[x]
)

sort_by = st.sidebar.radio(
    "📅 Sort by",
    ("publishedAt", "relevancy", "popularity"),
    format_func=lambda x: {
        "publishedAt": "Most Recent",
        "relevancy": "Most Relevant",
        "popularity": "Most Popular"
    }[x]
)

fetch_button = st.sidebar.button("🗞️ Fetch News (Last 15 Days)")

# -------------------------------
# FETCH FUNCTION
# -------------------------------
def fetch_news(keyword, language, sort_by):
    to_date = datetime.now()
    from_date = to_date - timedelta(days=15)

    params = {
        "q": keyword,
        "language": language,
        "from": from_date.strftime("%Y-%m-%d"),
        "to": to_date.strftime("%Y-%m-%d"),
        "sortBy": sort_by,
        "apiKey": API_KEY,
        "pageSize": 20,  # Limit results
    }

    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json().get("articles", [])
    else:
        st.error(f"Error fetching news: {response.status_code}")
        return []

# -------------------------------
# MAIN CONTENT
# -------------------------------
if fetch_button:
    with st.spinner("Fetching news from the last 15 days..."):
        articles = fetch_news(keyword, language, sort_by)

        if articles:
            st.success(f"✅ Found {len(articles)} recent news articles.")
            for article in articles:
                st.markdown("---")
                st.subheader(article.get("title", "No title available"))

                if article.get("urlToImage"):
                    st.image(article["urlToImage"], use_container_width=True)

                if article.get("description"):
                    st.write(article["description"])

                if article.get("publishedAt"):
                    pub_date = datetime.strptime(article["publishedAt"], "%Y-%m-%dT%H:%M:%SZ")
                    st.caption(f"🕒 Published on: {pub_date.strftime('%d %b %Y, %I:%M %p')}")

                st.markdown(f"[🔗 Read full article]({article['url']})")
        else:
            st.warning("No recent news found. Try a different keyword or language.")
else:
    st.info("👈 Enter a keyword and click 'Fetch News (Last 15 Days)'")

# -------------------------------
# FOOTER
# -------------------------------
st.markdown("---")
st.caption("🧠 Built by Yash • Powered by [NewsAPI.org](https://newsapi.org)")
