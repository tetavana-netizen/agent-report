import requests
from datetime import datetime

# ===== НАСТРОЙКИ (замените на свои) =====
MASHA_API_KEY = "sk-6ab63530ed4f6f3eebebc99160949a64a09245245e1803f7b43169728fc9700d"
MASHA_URL = "https://api.mashagpt.ru/v1/chat/completions"
TELEGRAM_TOKEN = "7987488702:AAHPKJTd9k5aFdDS3n1NEewHBa3MOJnqZys"
TELEGRAM_CHAT_ID = "-1004376400903"

COMPETITOR_BLOGS = [
    "https://kontur.ru/logistika/spravka",
    "https://astral.ru/aj/logistika-i-gruzoperevozki/",
    "https://dropcat.ru/blog",
    "https://taxcom.ru/baza-znaniy/perevozochnye-dokumenty/stati/",
    "https://saby.ru/articles/tms",
    "https://esphere.ru/blog/",
]

COMPETITOR_TG = [
    "https://t.me/kontur_logistiki",
    "https://t.me/EPD_Astral",
    "https://t.me/dropcat_ru",
    "https://t.me/taxcom_company",
    "https://t.me/sabytms",
    "https://t.me/sberkorus",
]

YOUR_NICHE = "Мы — сервис для обмена электронными перевозочными документами Айтиком.Логистика. Работаем с перевозчиками и грузоотправителями, помогаем перейти на электронный документооборот. Этот отчёт — для отдела маркетинга нашего сервиса. Нужны идеи публикаций, которые помогут привлекать новых клиентов, прогревать аудиторию и показывать нашу экспертизу в ЭПД."

def ask_masha(prompt):
    headers = {
        "Authorization": f"Bearer {MASHA_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "gpt-3.5-turbo",
        "messages": [
            {"role": "system", "content": "Ты — контент-стратег в сфере логистики и электронного документооборота."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }
    response = requests.post(MASHA_URL, headers=headers, json=data)
    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        return f"Ошибка API: {response.text}"

def send_telegram(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    max_len = 4000
    for i in range(0, len(text), max_len):
        chunk = text[i:i+max_len]
        requests.post(url, json={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": chunk,
            "parse_mode": "Markdown"
        })

def weekly_report():
    print(f"Запуск отчёта: {datetime.now()}")
    sources = "Блоги:\n" + "\n".join(COMPETITOR_BLOGS) + "\n\nTelegram-каналы:\n" + "\n".join(COMPETITOR_TG)
    
    prompt = f"""
    {YOUR_NICHE}
    
    Вот источники конкурентов в сфере ЭПД:
    {sources}
    
    Сделай две вещи:
    1. Найди публикации за последние 7 дней из этих блогов и Telegram-каналов.
    2. Подготовь отчёт для отдела маркетинга:
    📊 Обзор недели в сфере ЭПД
    🔥 Топ-3 публикации конкурентов
    💡 5-7 идей для нас (тема + формат + почему сработает)
    ⚡ Хук недели
    """
    
    print("Генерирую отчёт...")
    report = ask_masha(prompt)
    final = f"📊 *Еженедельный отчёт по конкурентам в ЭПД*\n\n{report}"
    send_telegram(final)
    print("Отчёт отправлен!")

weekly_report()
