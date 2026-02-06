import os

try:
    import requests  # optional dependency
except Exception:
    requests = None


def send_to_telegram(text: str) -> bool:
    token = os.getenv("TG_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TG_CHAT_ID", "").strip()
    if not token or not chat_id:
        return False

    if requests is None:
        # requests не встановлено — просто не шлемо, але і не падаємо
        return False

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    try:
        r = requests.post(url, json={"chat_id": chat_id, "text": text}, timeout=10)
        return r.status_code == 200
    except requests.RequestException:
        return False
