# Post Generator API

This project generates professional **LinkedIn-style posts** with:
- Recent news fetched from **NewsAPI**
- AI-generated **post content** (via Google Gemini LLM)
- AI-generated **image suggestion** (via OpenAI DALL·E)

Built using **FastAPI** 🚀

---

## 🚀 Setup Instructions

### 1. Clone Repository
```bash
git clone https://github.com/your-username/linkedin-post-generator.git
cd linkedin-post-generator
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup Environment Variables
Create a `.env` file:
```
GOOGLE_API_KEY=your_google_key
NEWS_API_KEY=your_newsapi_key
OPENAI_API_KEY=your_openai_key
```

### 4. Run the Server
```bash
uvicorn main:app --reload
```

API runs at:  
👉 `http://127.0.0.1:8000`  
Swagger docs at:  
👉 `http://127.0.0.1:8000/docs`

---

## 📌 API Usage

### Endpoint: `/generate-post`
**Method:** `POST`  
**Request Body:**
```json
{
  "topic": "Artificial Intelligence",
  "max_articles": 3
}
```

**Response Example:**
```json
{
  "topic": "Artificial Intelligence",
  "news_sources": [
    "https://example.com/news1",
    "https://example.com/news2"
  ],
  "linkedin_post": "🚀 The future of AI is here...\n\nKey insights:\n- ...",
  "image_suggestion": "https://openai-image-url"
}
```

### Health Check
```http
GET /
```
Response:
```json
{"message": "API is running! Visit /docs for Swagger UI."}
```

---

## 🛠️ Tech Stack
- **FastAPI** (Backend API + Swagger)
- **LangChain + Gemini** (Post generation)
- **OpenAI DALL·E** (Image generation)
- **NewsAPI** (Fetches latest articles)

---

