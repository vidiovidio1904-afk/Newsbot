"""Модуль для работы с Ollama API"""
import requests
from typing import Optional, Dict, List
from config import OLLAMA_HOST, OLLAMA_MODEL

class OllamaClient:
    def __init__(self):
        self.host = OLLAMA_HOST or "http://localhost:11434"
        self.model = OLLAMA_MODEL or "qwen2.5:0.5b"
        self.timeout = 60

    def chat(self, messages: List[Dict], temperature: float = 0.3) -> Optional[str]:
        url = f"{self.host}/api/chat"
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": temperature, "num_predict": 500}
        }
        try:
            response = requests.post(url, json=payload, timeout=self.timeout)
            response.raise_for_status()
            return response.json()["message"]["content"]
        except Exception as e:
            print(f"Ollama error: {e}")
            return None

    def summarize(self, text: str, max_length: int = 2000) -> str:
        prompt = f"Сделай краткое изложение текста (максимум {max_length} символов). Выдели главное.\n\nТекст:\n{text}\n\nКратко:"
        return self.chat([{"role": "user", "content": prompt}], 0.2) or text[:max_length]

    def categorize(self, text: str) -> List[str]:
        prompt = f"Определи 1-3 категории: Политика, Экономика, Происшествия, Спорт, Общество, ЖКХ, Культура, Образование.\n\nТекст:\n{text[:1500]}\n\nКатегории:"
        result = self.chat([{"role": "user", "content": prompt}], 0.1)
        return [c.strip() for c in (result or "Новости").split(",")][:3] if result else ["Новости"]

    def generate_hashtags(self, text: str, title: str) -> List[str]:
        prompt = f"Придумай 3-5 хэштегов для новости.\nЗаголовок: {title}\nТекст: {text[:500]}\n\nХэштеги:"
        result = self.chat([{"role": "user", "content": prompt}], 0.3)
        return [h for h in (result or "#новости").split() if h.startswith("#")][:5] if result else ["#новости"]

    def check_connection(self) -> bool:
        try:
            return requests.get(f"{self.host}/api/tags", timeout=5).status_code == 200
        except:
            return False

ollama = OllamaClient()
