import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ===== 你的专属配置，已经填好了 =====
TELEGRAM_TOKEN = "8564603594:AAHaU3zXU1OiIBJX5e20aTYDnjVjEKBGwu0"
DEEPSEEK_API_KEY = "sk-7FeStscDng4qdTnKL4uy4fMe5gSYSHxUxmEZkmO1MnQmhbOe"
API_URL = "https://api.chatanywhere.tech/v1/chat/completions"
# ===================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("你好！我是你的 DeepSeek 助手，有什么可以帮你的？")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    headers = {"Authorization": f"Bearer {DEEPSEEK_API_KEY}", "Content-Type": "application/json"}
    data = {"model": "deepseek-chat", "messages": [{"role": "user", "content": user_message}]}

    try:
        response = requests.post(API_URL, headers=headers, json=data, timeout=30)
        reply = response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        reply = f"出错了：{e}"

    await update.message.reply_text(reply)

if __name__ == "__main__":
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("机器人已启动...")
    app.run_polling()