import os
import requests
import json


OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
MODEL = "tinyllama"


def call_ollama(prompt: str, system_prompt: str = "") -> str:
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }
    if system_prompt:
        payload["system"] = system_prompt

    try:
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json=payload,
            timeout=120
        )
        if response.status_code == 200:
            return response.json().get("response", "").strip()
        else:
            return f"Error: {response.status_code} - {response.text}"
    except Exception as e:
        return f"Error: {str(e)}"


def summarize_text(text: str) -> str:
    prompt = f"""Summarize the following text in 2-3 sentences:

{text}

Summary:"""

    system_prompt = "You are a helpful assistant that summarizes text concisely."
    return call_ollama(prompt, system_prompt)


def extract_keywords(text: str) -> str:
    prompt = f"""Extract 5-10 key topics/keywords from the following text. Return only a comma-separated list:

{text}

Keywords:"""

    system_prompt = "You are a helpful assistant that extracts keywords from text. Return only keywords, no explanation."
    return call_ollama(prompt, system_prompt)


def analyze_text(text: str) -> str:
    prompt = f"""Analyze the following text and provide:
1. Main topics/theme
2. Tone/sentiment
3. Key insights or conclusions

Text:
{text}

Analysis:"""

    system_prompt = "You are a helpful assistant that analyzes text. Provide clear, structured insights."
    return call_ollama(prompt, system_prompt)


def process_with_ai(text: str) -> dict:
    summary = summarize_text(text)
    keywords = extract_keywords(text)
    analysis = analyze_text(text)

    return {
        "summary": summary,
        "keywords": keywords,
        "analysis": analysis
    }