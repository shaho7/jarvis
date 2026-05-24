import telebot
import requests
import time

BOT_TOKEN = "8848980930:AAHlpMGja7XgSnH--fG8lSBfEKp6HmcXq20"
HF_API_TOKEN = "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"

bot = telebot.TeleBot(8848980930:AAHlpMGja7XgSnH--fG8lSBfEKp6HmcXq20)

HF_API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"

def ai_reply(text):
    try:
        headers = {
            "Authorization": f"Bearer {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}"
        }

        payload = {
            "inputs": text,
            "parameters": {
                "max_new_tokens": 80
            }
        }

        response = requests.post(
            HF_API_URL,
            headers=headers,
            json=payload,
            timeout=60
        )

        result = response.json()

        if isinstance(result, list):
            generated = result[0].get("generated_text", "")

            if generated:
                return generated[:300]

        return "JARVIS на связи."

    except Exception as e:
        print(e)
        return "Ошибка AI."

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🤖 JARVIS активирован!"
    )

@bot.message_handler(func=lambda m: True)
def chat(message):
    reply = ai_reply(message.text)

    bot.send_message(
        message.chat.id,
        reply
    )

print("JARVIS STARTED")

while True:
    try:
        bot.polling(none_stop=True)
    except Exception as e:
        print(e)
        time.sleep(5)
