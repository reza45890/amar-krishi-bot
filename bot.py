import os
from io import BytesIO
from threading import Thread
from flask import Flask
from PIL import Image
import telebot
from google import genai

TELEGRAM_TOKEN = "9149881685:AAH8gMVzE6lCNF-SzQ80XqL6vD70C1wxWiw"
GEMINI_API_KEY = "AQ.Ab8RN6JeE4zB8wFNyuVwfe33px4jKtE0j5Jtw81t-qOCcZqWHg"

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = genai.Client(api_key=GEMINI_API_KEY)

app = Flask(__name__)

@app.route('/')
def home():
    return "Amar Krishi Bondhu Bot is Running 24/7!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "আসসালামু আলাইকুম! 🌱\n"
        "আমি আপনার ডিজিটাল কৃষি সহকারী। আপনার ফসলের আক্রান্ত পাতার একটি স্পষ্ট ছবি তুলে এখানে পাঠান। "
        "আমি রোগটি শনাক্ত করে সহজ বাংলায় ঘরোয়া প্রতিকার ও সরকারি কৃষি অফিস অনুমোদিত সমাধান বলে দেব।"
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    try:
        bot.reply_to(message, "ছবিটি বিশ্লেষণ করা হচ্ছে, কয়েক সেকেন্ড অপেক্ষা করুন... 🔍")
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        image = Image.open(BytesIO(downloaded_file))

        prompt = """
        তুমি বাংলাদেশের একজন অভিজ্ঞ কৃষি কর্মকর্তা। প্রদত্ত ফসলের পাতার ছবিটি ভালোভাবে পর্যবেক্ষণ করো। 
        যদি এটি কোনো গাছ বা পাতার ছবি না হয়, তবে বিনয়ের সাথে বলো যেন আক্রান্ত পাতার ছবি পাঠানো হয়।
        আর যদি এটি আক্রান্ত পাতার ছবি হয়, তবে বাংলাদেশের কৃষি সম্প্রসারণ অধিদপ্তর (DAE)-এর নির্দেশিকা অনুসরণ করে একদম সহজ ও প্রাঞ্জল বাংলায় নিচের ৪টি পয়েন্টে উত্তর দাও:

        ১. ফসল ও রোগের নাম: (ফসলটি কী এবং রোগটির প্রচলিত বাংলা নাম কী)
        ২. রোগের লক্ষণ: (ছবিতে কী কী লক্ষণ দেখা যাচ্ছে তা সংক্ষেপে)
        ৩. ঘরোয়া ও জৈব প্রতিকার: (কীটনাশক ছাড়া প্রাথমিক বা ঘরোয়াভাবে কী করা যায়)
        ৪. সরকারি কৃষি অফিস অনুমোদিত সমাধান: (বাংলাদেশে অনুমোদিত ছত্রাকনাশক বা কীটনাশকের জেনেরিক নাম ও প্রয়োগমাত্রা, এবং স্থানীয় উপ-সহকারী কৃষি কর্মকর্তার পরামর্শ নেওয়ার কথা উল্লেখ করবে)।
        """

        input_data = (image, prompt)
        response = client.models.generate_content(
            model='gemini-3.5-flash-lite',
            contents=input_data
        )
        bot.reply_to(message, response.text)

    except Exception as e:
        bot.reply_to(message, "দুঃখিত, ছবিটি প্রক্রিয়াকরণে সমস্যা হয়েছে। আবার চেষ্টা করুন।")
        print(f"Error: {e}")

if __name__ == "__main__":
    Thread(target=run_web).start()
    bot.infinity_polling()
