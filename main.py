import requests
import asyncio
from telegram import Bot
from telegram.constants import ParseMode

def fetch_data(slug):
    url = f'https://api.wordpress.org/stats/plugin/1.0/downloads.php?slug={slug}&historical_summary=1'
    response = requests.get(url)
    data = response.json()
    return data

def format_message(slug, data):
    return f"<strong>Plugin: {slug}</strong>\nToday: {data['today']}\nYesterday: {data['yesterday']}\nLast Week: {data['last_week']}\nAll Time: {data['all_time']}\n"
# list all of the plugins here, example:
plugins = ['wordfence', '...']

async def send_telegram_message(token, chat_id, message):
    bot = Bot(token=token)
    await bot.send_message(chat_id=chat_id, text=message, parse_mode=ParseMode.HTML)

def lambda_handler(event, context):
    messages = []
    for plugin in plugins:
        data = fetch_data(plugin)
        message = format_message(plugin, data)
        messages.append(message)

    final_message = "\n".join(messages)
# list your credentials, if you need - make it more secure
    TELEGRAM_BOT_TOKEN = ''
    TELEGRAM_CHAT_ID = ''

    asyncio.run(send_telegram_message(TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, final_message))
    return {
        'statusCode': 200,
        'body': 'Message sent successfully'
    }

