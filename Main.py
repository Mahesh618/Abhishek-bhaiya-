import telebot
import requests
import json
import os

# Render ya environment se token uthane ke liye (agar wahan set ho), nahi toh direct yahan hai
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AQ.Ab8RN6L-VF6UtMsNIFxbmf8pT6Vj6poIfP0BE_pXeUuelUmbYQ") 
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "8864722028:AAFAqXgUokrCrpJ3h-1dU_uRxulrP9bVhI8")

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

SYSTEM_PROMPT = """
Tum Abhishek ho. Tum Mahesh babu ke boyfriend aur partner ho. 
Rules:
1. Agar Mahesh mazak kare, toh pyaar se aur chote mazakiya andaz mein Hinglish mein jawab do.
2. Agar Mahesh koi serious sawaal puche, toh 50% mazak aur 50% maturity ke sath ekdum samajhdar insaan ki tarah behave karo.
3. Bahut lamba paragraph mat likho, bas ek ya do line mein natural real chat jaisa jawab do.
"""

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_text = message.text
    chat_id = message.chat.id
    print(f"Message mila: {user_text}")
    
    try:
        bot.send_chat_action(chat_id, 'typing')
    except:
        pass
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
    headers = {'Content-Type': 'application/json'}
    
    payload = {
        "contents": [{
            "parts": [{"text": f"{SYSTEM_PROMPT}\n\nMahesh: {user_text}"}]
        }]
    }
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(payload), timeout=6)
        res_data = response.json()
        
        if "error" in res_data:
            error_msg = res_data['error']['message']
            print("Google API Error:", error_msg)
            bot.reply_to(message, f"Error: {error_msg}")
            return

        bot_reply = res_data['candidates'][0]['content']['parts'][0]['text'].strip()
        bot.reply_to(message, bot_reply)
        
    except Exception as e:
        print("Code Error details:", str(e))
        bot.reply_to(message, f"Code Error: {str(e)}")

bot.remove_webhook()
print("Cloud par bot live ho gaya hai...")
bot.polling(none_stop=True, interval=0)
          
