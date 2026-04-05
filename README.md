# YouTube AI Summarizer

An AI-powered YouTube video summarizer built with **Streamlit**, **Groq API** (free), and **LLaMA 3**. Paste any YouTube URL and get an instant AI-generated summary in 4 different styles - completely free, no credit card required.



## Features

- Paste any YouTube URL with captions
- 4 summary styles — Bullets, Detailed, Key Takeaways, ELI5
- Powered by LLaMA 3 via Groq (extremely fast inference)
- API key loaded securely from `.env` file
- Shows word count, character count stats
- Custom dark UI built with Streamlit

---

## Tech Stack

| Tool | Purpose | Cost |
|------|---------|------|
| [Streamlit](https://streamlit.io) | Frontend UI | Free |
| [youtube-transcript-api](https://pypi.org/project/youtube-transcript-api/) | Fetch video captions | Free |
| [Groq API](https://console.groq.com) | LLM inference engine | Free tier |
| [LLaMA 3.1 8B Instant](https://groq.com) | Summarization model | Free via Groq |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Secure API key loading | Free |


## Getting Started

### Prerequisites
- Python 3.10 or higher
- A free Groq API key ([get one here](https://console.groq.com))

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/youtube-summarizer.git
cd youtube-summarizer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up your API key
```bash
cp .env.example .env
```
Open `.env` and replace the placeholder with your real Groq API key:
```
GROQ_API_KEY=gsk_your_actual_key_here
```

### 4. Run the app
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
youtube-summarizer/
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env.example         # API key template (safe to commit)
├── .env                 # Your actual API key (never commit this!)
├── .gitignore           # Prevents .env from being pushed
└── README.md            # This file
```


## How It Works

```
User pastes URL
      ↓
Extract video ID (regex)
      ↓
Fetch transcript (YouTube API)
      ↓
Trim + build prompt
      ↓
Send to Groq → LLaMA 3
      ↓
Display summary
```

1. The app extracts the 11-character video ID from any YouTube URL format
2. `youtube-transcript-api` fetches the auto-generated or manual captions
3. The transcript is trimmed to 12,000 characters and sent to Groq's API
4. LLaMA 3 generates a summary in the selected style
5. Results are displayed with word/character stats and a raw transcript viewer


## Limitations

- Only works on videos that have captions enabled
- Transcript is trimmed to ~12,000 characters (very long videos may lose later content)
- Groq free tier: ~14,400 requests/day (more than enough for personal use)


## License

This project is licensed under the MIT License — feel free to use, modify, and distribute.


## Author

Built by **Yashvit Gauri** — BTech student passionate about Generative AI.
