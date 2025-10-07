import arxiv
import requests
import json
import os
from tqdm import tqdm

# Folder to save structured data
OUTPUT_DIR = "processed_data"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Semantic Scholar API endpoint
SEMANTIC_SCHOLAR_URL = "https://api.semanticscholar.org/graph/v1/paper/search"

# List of research topics
topics = ["Artificial Intelligence", "Machine Learning", "Natural Language Processing"]

def fetch_arxiv_papers(topic, max_results=5):
    results = []
    search = arxiv.Search(
        query=topic,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )
    for paper in search.results():
        results.append({
            "source": "arXiv",
            "title": paper.title,
            "authors": [a.name for a in paper.authors],
            "abstract": paper.summary,
            "published": paper.published.strftime("%Y-%m-%d"),
            "url": paper.entry_id
        })
    return results

def fetch_semanticscholar_papers(topic, max_results=5):
    results = []
    params = {
        "query": topic,
        "limit": max_results,
        "fields": "title,authors,year,abstract,url"
    }
    response = requests.get(SEMANTIC_SCHOLAR_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        for paper in data.get("data", []):
            results.append({
                "source": "Semantic Scholar",
                "title": paper.get("title"),
                "authors": [a.get("name") for a in paper.get("authors", [])],
                "abstract": paper.get("abstract"),
                "published": str(paper.get("year")),
                "url": paper.get("url")
            })
    else:
        print(f"❌ Failed to fetch from Semantic Scholar for {topic} (Status {response.status_code})")
    return results

def save_json(topic, papers):
    filename = f"{OUTPUT_DIR}/{topic.replace(' ', '_')}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(papers, f, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    for topic in tqdm(topics, desc="Topics"):
        all_papers = []
        # Fetch from arXiv
        all_papers.extend(fetch_arxiv_papers(topic))
        # Fetch from Semantic Scholar
        all_papers.extend(fetch_semanticscholar_papers(topic))
        # Save JSON
        save_json(topic, all_papers)
        print(f"✅ Saved {len(all_papers)} papers for {topic}")

