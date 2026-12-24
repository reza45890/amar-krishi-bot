import os
from io import BytesIO
from threading import Thread
from flask import Flask
from PIL import Image
from gtts import gTTS
import telebot
from google import genai

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "").strip()
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = genai.Client(api_key=GEMINI_API_KEY)

app = Flask(__name__)

@app.route('/')
def home():
    return "Amar Krishi Bondhu Bot with Voice AI is Running 24/7!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "আসসালামু আলাইকুম! 🌱\n"
        "আমি আপনার ডিজিটাল কৃষি সহকারী। আপনার ফসলের আক্রান্ত পাতার একটি স্পষ্ট ছবি তুলে এখানে পাঠান। "
        "আমি রোগটি শনাক্ত করে সহজ বাংলায় লিখে ও অডিও ভয়েস মেসেজের মাধ্যমে ঘরোয়া প্রতিকার ও সরকারি কৃষি অফিস অনুমোদিত সমাধান বলে দেব।"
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

        তুমি বাংলাদেশের কৃষকদের জন্য তৈরি একটি এআই (AI) কৃষি সহায়ক বট। উত্তরের শুরুতে 'আসসালামু আলাইকুম, প্রিয় কৃষক ভাই/বোন,' বলে সম্ভাষণ জানাবে (কখনোই 'নমস্কার' লিখবে না এবং নিজেকে মানুষ বা সরকারি কৃষি কর্মকর্তা হিসেবে পরিচয় দেবে না)। বাংলাদেশ কৃষি সম্প্রসারণ অধিদপ্তরের (DAE) নির্দেশিকা অনুযায়ী সহজ বাংলায় রোগের নাম, লক্ষণ ও প্রতিকার জানাবে। এবং উত্তরের একদম শেষে ছোট করে লিখে দেবে: 'বিঃদ্রঃ এটি একটি এআই-ভিত্তিক প্রাথমিক পরামর্শ; চূড়ান্তভাবে কীটনাশক প্রয়োগের আগে নিকটস্থ উপসহকারী কৃষি কর্মকর্তার পরামর্শ নিন।'


        ১. ফসলটি রোগের নাম: (ফসলটি কী এবং রোগটির প্রচলিত বাংলা নাম কী)
        ২. রোগের লক্ষণ: (ছবিতে কী কী লক্ষণ দেখা যাচ্ছে তা সংক্ষেপে)
        ৩. ঘরোয়া ও জৈব প্রতিকার: (কীটনাশক ছাড়া প্রাথমিক বা ঘরোয়াভাবে কী করা যায়)
        ৪. সরকারি কৃষি অফিস অনুমোদিত সমাধান: (বাংলাদেশে অনুমোদিত ছত্রাকনাশক বা কীটনাশকের নাম ও প্রয়োগমাত্রা, এবং কৃষিনীয় উপ-সহকারী কৃষি কর্মকর্তার পরামর্শ নেওয়ার কথা উল্লেখ করবে)।
        """

        input_data = (image, prompt)
        response = client.models.generate_content(
            model='gemini-3.5-flash-lite',
            contents=input_data
        )
        
        reply_text = response.text
        bot.reply_to(message, reply_text)

        # বাংলা টেক্সট থেকে অডিও ভয়েস মেসেজ তৈরি ও পাঠানো
        clean_text = reply_text.replace("*", "").replace("#", "")
        tts = gTTS(text=clean_text, lang='bn')
        voice_io = BytesIO()
        tts.write_to_fp(voice_io)
        voice_io.seek(0)
        bot.send_voice(message.chat.id, voice_io, caption="🔊 সমাধানটি অডিওতে শুনুন")
# প্রাইভেট চ্যানেলে সংখ্যাসহ ব্যবহারকারীর রিপোর্ট পাঠানো
        log_channel = os.environ.get("LOG_CHANNEL_ID", "").strip()
        if log_channel:
            user_name = message.from_user.first_name or "Unknown"
            user_id = message.chat.id
            summary = clean_text[:150].replace("\n", " ") + "..."
            
            # চ্যানেলে মেসেজ পাঠিয়ে মেসেজ আইডি থেকেই মোট সংখ্যা বের করা
            sent = bot.send_message(log_channel, "⏳ রিপোর্ট তৈরি হচ্ছে...")
            total_count = sent.message_id - 2  # চ্যানেল তৈরি ও 'Hi' মেসেজ বাদ দিয়ে আসল সংখ্যা
            
            log_msg = (
                f"📊 নতুন ব্যবহার রিপোর্ট (#{total_count})\n"
                f"👤 নাম: {user_name}\n"
                f"🆔 User ID: {user_id}\n"
                f"🌿 ফলাফল: {summary}"
            )
            bot.edit_message_text(log_msg, log_channel, sent.message_id)
            
    except Exception as e:
        bot.reply_to(message, "দুঃখিত, ছবিটি প্রক্রিয়াকরণে সমস্যা হয়েছে। আবার চেষ্টা করুন।")
        print(f"Error: {e}")

if __name__ == "__main__":
    Thread(target=run_web).start()
    bot.infinity_polling()
