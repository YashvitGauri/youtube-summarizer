import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
import re
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

# Page config
st.set_page_config(
    page_title="YT Summarizer",
    page_icon="▶",
    layout="centered",
)

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

/* ── Reset & base ── */
* { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
    color: #e8e6e0 !important;
    font-family: 'DM Mono', monospace !important;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 60% 40% at 70% 10%, rgba(255,80,30,0.08) 0%, transparent 60%),
        radial-gradient(ellipse 50% 30% at 20% 80%, rgba(255,180,0,0.05) 0%, transparent 60%),
        #0a0a0f !important;
}

/* hide streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
}
.hero-badge {
    display: inline-block;
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #ff5a1f;
    border: 1px solid rgba(255,90,31,0.35);
    padding: 0.3rem 0.85rem;
    border-radius: 2px;
    margin-bottom: 1.2rem;
}
.hero h1 {
    font-family: 'Syne', sans-serif !important;
    font-size: clamp(2.2rem, 6vw, 3.8rem) !important;
    font-weight: 800 !important;
    line-height: 1.05 !important;
    letter-spacing: -0.02em !important;
    color: #f0ede6 !important;
    margin: 0 0 0.6rem !important;
}
.hero h1 span { color: #ff5a1f; }
.hero-sub {
    font-size: 0.8rem;
    color: #7a7870;
    letter-spacing: 0.05em;
}

/* ── Input card ── */
.input-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 6px;
    padding: 1.8rem;
    margin: 1.5rem 0;
}

/* ── Streamlit input overrides ── */
[data-testid="stTextInput"] input {
    background: rgba(0,0,0,0.4) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 4px !important;
    color: #e8e6e0 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85rem !important;
    padding: 0.75rem 1rem !important;
}
[data-testid="stTextInput"] input:focus {
    border-color: rgba(255,90,31,0.5) !important;
    box-shadow: 0 0 0 2px rgba(255,90,31,0.1) !important;
}
[data-testid="stTextInput"] label {
    color: #9a9890 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
}

/* ── Select box ── */
[data-testid="stSelectbox"] label {
    color: #9a9890 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
}
[data-testid="stSelectbox"] > div > div {
    background: rgba(0,0,0,0.4) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    color: #e8e6e0 !important;
    font-family: 'DM Mono', monospace !important;
}

/* ── Button ── */
[data-testid="stButton"] > button {
    background: #ff5a1f !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.8rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 4px !important;
    padding: 0.65rem 2rem !important;
    width: 100% !important;
    transition: all 0.15s ease !important;
}
[data-testid="stButton"] > button:hover {
    background: #ff7040 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 20px rgba(255,90,31,0.3) !important;
}

/* ── Result card ── */
.result-wrap {
    margin-top: 2rem;
}
.result-header {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 1rem;
}
.result-header-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #ff5a1f;
}
.result-header-line {
    flex: 1;
    height: 1px;
    background: rgba(255,90,31,0.2);
}
.result-box {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(255,255,255,0.07);
    border-left: 3px solid #ff5a1f;
    border-radius: 0 6px 6px 0;
    padding: 1.5rem 1.8rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.82rem;
    line-height: 1.9;
    color: #d8d6d0;
    white-space: pre-wrap;
}

/* ── Transcript expander ── */
[data-testid="stExpander"] {
    background: rgba(255,255,255,0.02) !important;
    border: 1px solid rgba(255,255,255,0.06) !important;
    border-radius: 6px !important;
}
[data-testid="stExpander"] summary {
    color: #7a7870 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.05em !important;
}

/* ── Metrics row ── */
.metrics-row {
    display: flex;
    gap: 1rem;
    margin: 1.2rem 0;
}
.metric-pill {
    flex: 1;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 4px;
    padding: 0.7rem 1rem;
    text-align: center;
}
.metric-pill .val {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: #ff5a1f;
}
.metric-pill .lbl {
    font-size: 0.62rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #5a5850;
    margin-top: 0.15rem;
}

/* ── Error / info ── */
[data-testid="stAlert"] {
    background: rgba(255,90,31,0.08) !important;
    border: 1px solid rgba(255,90,31,0.2) !important;
    border-radius: 4px !important;
    color: #e8cfc0 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.78rem !important;
}

/* ── Spinner ── */
[data-testid="stSpinner"] {
    color: #ff5a1f !important;
}

/* ── Divider ── */
hr {
    border: none !important;
    border-top: 1px solid rgba(255,255,255,0.06) !important;
    margin: 2rem 0 !important;
}

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 2rem 0 1rem;
    font-size: 0.65rem;
    color: #3a3830;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}
</style>
""", unsafe_allow_html=True)


# Helpers

def extract_video_id(url: str) -> str | None:
    patterns = [
        r"(?:v=|\/)([0-9A-Za-z_-]{11})",
        r"youtu\.be\/([0-9A-Za-z_-]{11})",
        r"embed\/([0-9A-Za-z_-]{11})",
    ]
    for p in patterns:
        m = re.search(p, url)
        if m:
            return m.group(1)
    return None


def get_transcript(video_id: str) -> str:
    try:
        # New API (>= 0.7.0): use FetchedTranscript object
        ytt = YouTubeTranscriptApi()
        transcript = ytt.fetch(video_id)
        return " ".join(chunk.text for chunk in transcript)
    except AttributeError:
        # Fallback for older API versions
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        return " ".join(chunk["text"] for chunk in transcript)


def summarize_with_groq(transcript: str, style: str, api_key: str) -> str:
    style_prompts = {
        "Concise (3-5 bullets)": "Summarize the following YouTube transcript in exactly 3-5 bullet points. Be concise and extract only the most important ideas.",
        "Detailed paragraph": "Write a detailed 2-3 paragraph summary of the following YouTube transcript. Cover the main points, key arguments, and conclusions.",
        "Key takeaways": "Extract 5-7 key takeaways from the following YouTube transcript. Format each as a short, actionable insight.",
        "ELI5 (Simple)": "Summarize the following YouTube transcript as if explaining to a 10-year-old. Use simple language, short sentences, and avoid jargon.",
    }

    prompt = style_prompts.get(style, style_prompts["Concise (3-5 bullets)"])
    max_chars = 12000
    trimmed = transcript[:max_chars] + ("..." if len(transcript) > max_chars else "")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": "You are an expert summarizer. Be clear, accurate, and structured."},
            {"role": "user", "content": f"{prompt}\n\nTRANSCRIPT:\n{trimmed}"},
        ],
        "max_tokens": 800,
        "temperature": 0.4,
    }

    resp = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"].strip()


# UI

st.markdown("""
<div class="hero">
    <div class="hero-badge">▶ AI-Powered</div>
    <h1>YouTube<br><span>Summarizer</span></h1>
    <p class="hero-sub">Paste any video URL · Get instant AI summaries · Free via Groq</p>
</div>
""", unsafe_allow_html=True)

# Load API key from .env
api_key = os.getenv("GROQ_API_KEY", "")

st.markdown('<div class="input-card">', unsafe_allow_html=True)

url = st.text_input(
    "YouTube URL",
    placeholder="https://www.youtube.com/watch?v=...",
)

style = st.selectbox(
    "Summary Style",
    ["Concise (3-5 bullets)", "Detailed paragraph", "Key takeaways", "ELI5 (Simple)"],
)

run = st.button("Generate Summary →")
st.markdown('</div>', unsafe_allow_html=True)

# Logic

if run:
    if not api_key:
        st.error("No Groq API key found. Add GROQ_API_KEY=your_key to your .env file and restart the app.")
    elif not url:
        st.error("Please paste a YouTube URL.")
    else:
        video_id = extract_video_id(url)
        if not video_id:
            st.error("Couldn't extract a video ID from that URL. Make sure it's a valid YouTube link.")
        else:
            with st.spinner("Fetching transcript..."):
                try:
                    transcript = get_transcript(video_id)
                except TranscriptsDisabled:
                    st.error("Transcripts are disabled for this video. Try a different one.")
                    st.stop()
                except NoTranscriptFound:
                    st.error("No transcript found for this video (it may not have captions).")
                    st.stop()
                except Exception as e:
                    st.error(f"Error fetching transcript: {e}")
                    st.stop()

            word_count = len(transcript.split())
            char_count = len(transcript)

            st.markdown(f"""
            <div class="metrics-row">
                <div class="metric-pill"><div class="val">{word_count:,}</div><div class="lbl">Words</div></div>
                <div class="metric-pill"><div class="val">{char_count:,}</div><div class="lbl">Characters</div></div>
                <div class="metric-pill"><div class="val">{style.split()[0]}</div><div class="lbl">Style</div></div>
            </div>
            """, unsafe_allow_html=True)

            with st.spinner("Summarizing with Groq (LLaMA 3)..."):
                try:
                    summary = summarize_with_groq(transcript, style, api_key)
                except requests.exceptions.HTTPError as e:
                    if e.response.status_code == 401:
                        st.error("Invalid Groq API key. Please check and try again.")
                    else:
                        st.error(f"Groq API error: {e}")
                    st.stop()
                except Exception as e:
                    st.error(f"Error calling Groq: {e}")
                    st.stop()

            st.markdown("""
            <div class="result-wrap">
                <div class="result-header">
                    <span class="result-header-label">Summary</span>
                    <div class="result-header-line"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f'<div class="result-box">{summary}</div>', unsafe_allow_html=True)

            with st.expander("View raw transcript"):
                st.text(transcript[:3000] + ("..." if len(transcript) > 3000 else ""))

st.markdown('<div class="footer">Built with Streamlit · Groq · LLaMA 3 · youtube-transcript-api</div>', unsafe_allow_html=True)
