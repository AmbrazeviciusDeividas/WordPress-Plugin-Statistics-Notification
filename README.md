# WordPress-Plugin-Statistics-Notification
WordPress Plugin Statistics Notification - Get notifications about your plugin statistics of daily weekly and total installs

This project is a Python-based function that fetches daily download statistics for specific WordPress plugins and sends a summary report to a Telegram chat.

## Features
- Fetches real-time data from the WordPress.org Plugin API.
- Aggregates stats (Today, Yesterday, Last Week, All Time).
- Sends a formatted HTML message to a specified Telegram Chat or Channel.
- Designed to run on AWS Lambda via a Schedule (EventBridge) or URL Endpoint (API Gateway).

## Prerequisites
- Python 3.8 or higher
- An AWS Account
- A Telegram Bot (Create one via [@BotFather](https://t.me/botfather))

## 📦 Dependencies
This project uses external libraries that are not included in the standard AWS Lambda runtime. You must package these with your code:
- `requests`
- `python-telegram-bot`

## ⚙️ Configuration (Environment Variables)
To keep credentials secure, this script uses **Environment Variables**. You must set these in your AWS Lambda configuration:

| Variable | Description |
| :--- | :--- |
| `TELEGRAM_BOT_TOKEN` | The token provided by BotFather (e.g., `12345:ABC-DEF...`) |
| `TELEGRAM_CHAT_ID` | The Chat ID where messages will be sent (e.g., `-100123456789`) |
