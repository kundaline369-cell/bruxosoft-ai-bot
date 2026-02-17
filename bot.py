from openai import OpenAI
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pergunta = update.message.text

    resposta = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[
            {"role": "system", "content": "Você é a IA estratégica da BruxoSoft. Direta, inteligente e focada em resultado."},
            {"role": "user", "content": pergunta}
        ]
    )

    await update.message.reply_text(resposta.choices[0].message.content)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))

print("BOT INICIADO...")
app.run_polling()
