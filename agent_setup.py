import os
import requests
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from openai import OpenAI  # Correct import for the current API

# Load environment variables
dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path)

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

# Initialize OpenAI client for the current API
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# News API endpoint
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
NEWS_API_ENDPOINT = "https://newsapi.org/v2/everything"

def fetch_recent_news(topic: str, max_articles=3):
    """Fetch recent news URLs from NewsAPI."""
    params = {
        "q": topic,
        "apiKey": NEWS_API_KEY,
        "pageSize": max_articles,
        "sortBy": "publishedAt",
        "language": "en"
    }
    try:
        response = requests.get(NEWS_API_ENDPOINT, params=params, timeout=10)
        response.raise_for_status()
        articles = response.json().get("articles", [])
        return [a["url"] for a in articles if a.get("url")]
    except Exception as e:
        print(f"Error fetching news for {topic}: {e}")
        return []

def generate_image_from_news(topic: str, news_urls: list):
    """Generate a professional LinkedIn-style image using OpenAI DALL·E with current API."""
    # Create a detailed prompt for image generation
    prompt = f"""
    Create a professional, high-quality LinkedIn header image representing: '{topic}'.
    Style: Corporate, professional, engaging, modern design.
    Composition: Clean, not too busy, with relevant symbolic elements.
    Color scheme: Professional palette suitable for LinkedIn.
    Aspect ratio: 1:1 square format.
    Text: No text or logos in the image.
    """
    
    try:
        # Use the current API format
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt[:800],  # Truncate if too long
            n=1,
            size="1024x1024",
            quality="standard"
        )
        return response.data[0].url
    except Exception as e:
        print(f"OpenAI Image API error for {topic}: {e}")
        return "https://via.placeholder.com/1024x1024.png?text=AI+Image+Error"

def fetch_news_and_generate_post(topic: str, max_articles=3):
    """
    Fetch recent news, generate a LinkedIn-style post, and create an AI image.
    Returns a fully populated JSON.
    """
    print(f"Processing topic: {topic}")
    
    # 1️⃣ Fetch news
    news_sources = fetch_recent_news(topic, max_articles=max_articles)
    print(f"Found {len(news_sources)} news articles")
    
    # 2️⃣ Generate LinkedIn post using Gemini LLM
    post_prompt = f"""
    You are a professional content writer for LinkedIn. Create an engaging post about "{topic}".
    
    GUIDELINES:
    - Write in a professional but engaging tone
    - Start with an attention-grabbing headline
    - Include key insights from these articles: {news_sources}
    - Structure with clear paragraphs and bullet points for readability
    - Add relevant hashtags at the end
    - Keep it between 3-5 paragraphs
    - Focus on insights and implications rather than just summarizing
    
    Make it valuable for LinkedIn professionals interested in this topic.
    """
    
    try:
        message = HumanMessage(content=post_prompt[:3000])
        linkedin_post = llm.invoke([message]).content
        print("Successfully generated LinkedIn post")
    except Exception as e:
        print(f"Gemini LLM error for {topic}: {e}")
        linkedin_post = f"## {topic}\n\nDiscussion about {topic} based on recent news developments. [Post generation error]"

    # 3️⃣ Generate AI image
    image_url = generate_image_from_news(topic, news_sources)
    print(f"Generated image URL: {image_url}")

    # 4️⃣ Return complete JSON
    return {
        "topic": topic,
        "news_sources": news_sources,
        "linkedin_post": linkedin_post,
        "image_suggestion": image_url
    }

# Example usage and test
if __name__ == "__main__":
    # Test with a simple topic
    result = fetch_news_and_generate_post("Technology Innovation")
    print("\n" + "="*50)
    print("Generated content:")
    print(f"Topic: {result['topic']}")
    print(f"News sources: {result['news_sources']}")
    print(f"Post length: {len(result['linkedin_post'])} characters")
    print(f"Image URL: {result['image_suggestion']}")
    print("="*50)
    print("Post content preview:")
    print(result['linkedin_post'][:200] + "...")


# def test_image_generation():
#     try:
#         client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
#         response = client.images.generate(
#             model="dall-e-3",
#             prompt="A simple test image of a blue circle on white background",
#             n=1,
#             size="256x256"
#         )
#         print("Image generation successful:", response.data[0].url)
#         return True
#     except Exception as e:
#         print("Error details:", str(e))
#         return False

# test_image_generation()