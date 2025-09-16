from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent_setup import fetch_recent_news, generate_image_from_news, fetch_news_and_generate_post

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PostRequest(BaseModel):
    topic: str
    max_articles: int = 3  # optional number of articles to fetch

@app.post("/generate-post")
def generate_post(request: PostRequest):
    topic = request.topic
    max_articles = request.max_articles

    # 1️⃣ Fetch news with dynamic queries
    news_sources = fetch_recent_news(topic, max_articles=max_articles)

    # 2️⃣ Generate LinkedIn post using your existing function
    result = fetch_news_and_generate_post(topic)
    result["news_sources"] = news_sources  # override with dynamically fetched news

    # 3️⃣ Generate AI image based on news URLs
    image_url = generate_image_from_news(topic, news_sources)
    result["image_suggestion"] = image_url

    return result

@app.get("/")
def root():
    return {"message": "API is running! Visit /docs for Swagger UI."}
