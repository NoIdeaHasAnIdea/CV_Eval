import json
import requests
from google import genai
from google.genai import types
from config import API_KEY 


def read_text(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def save_json(data, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def generate_prompt(jd_text, cv_text):
    prompt = f"""Salīdzini šos divus tekstus:

Darba apraksts:
{jd_text}

Kandidāta CV:
{cv_text}

Novērtējumi:
- Novērtē atbilstības punktus (0-100)
- Sniedz īsu aprakstu par atbilstību
- Izceļ galvenās prasmes un pieredzi
- Norādi trūkstošās prasības, ja tādas ir
- Galīgais verdikts: "strong match", "possible match", "not a match"
"""
    return prompt

def call_gemini(prompt):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "prompt": prompt,
        "temperature": 0.3,
        "max_tokens": 1000,
        "model": "gemini-flash-2.5",
        "response_format": "json"
    }
   