# Telegram quiz delivery

Daily lessons include `lessons/YYYY-MM-DD/quiz.json`. Pushing a new quiz file
triggers the `Send Telegram quiz` GitHub Actions workflow, which sends the
questions as Telegram quiz polls to the course owner.

Required repository secrets (Settings -> Secrets and variables -> Actions):
- `TELEGRAM_BOT_TOKEN` - bot token from BotFather, raw value without the `bot` prefix
- `TELEGRAM_CHAT_ID` - numeric chat id of the course owner
