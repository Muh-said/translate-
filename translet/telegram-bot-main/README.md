# Telegram Bot with Transliteration & Voice

## Description
This bot:
- Transliterates text between Latin/Kiril
- Translates text to ENG, RUS, UZ (placeholder)
- Sends voice version of the text

## How to run locally

1. Create a `.env` file in this directory with your new BotFather token:
```dotenv
BOT_TOKEN=your_new_bot_token
```
The token previously hard-coded in `config.py` was exposed. Revoke it with BotFather and use a newly generated token. Keep `.env` private; it is ignored by Git.

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Start the bot from this directory:
```bash
python bot1.py
```

Stop it with `Ctrl+C`.

## Deploy to Render

Create a **Web Service** from the repository containing this folder and set:

- Root Directory: `translet/telegram-bot-main` (when using the workspace's parent repository)
- Build Command: `pip install -r requirements.txt`
- Start Command: `python bot1.py`
- Environment Variable: `BOT_TOKEN` with the newly rotated BotFather token
- Instance Type: `Free` for $0 hosting

The service responds at `/health`. Render Free services can sleep after inactivity, which pauses bot polling; use an external uptime monitor to request `/health` regularly, or choose an always-on plan for reliable delivery.
