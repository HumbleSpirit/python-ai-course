#!/usr/bin/env python3
"""Send today's quiz polls to Telegram. Token/chat id come from GitHub secrets."""
import json
import os
import subprocess
import urllib.request


def find_quiz_files():
    explicit = os.environ.get("QUIZ_PATH", "").strip()
    if explicit:
        return [explicit]
    out = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=A", "HEAD^", "HEAD"],
        capture_output=True, text=True, check=False,
    ).stdout
    return [p for p in out.splitlines() if p.startswith("lessons/") and p.endswith("/quiz.json")]


def api(token, method, params):
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = json.dumps(params).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read().decode("utf-8"))
    if not result.get("ok"):
        raise RuntimeError(f"Telegram {method} failed: {result}")
    return result


def main():
    token = os.environ["TELEGRAM_BOT_TOKEN"].strip()
    if token.startswith("bot"):
        token = token[3:]
    chat_id = os.environ["TELEGRAM_CHAT_ID"].strip()
    files = find_quiz_files()
    if not files:
        print("No new quiz.json in this push, nothing to send.")
        return
    for path in files:
        with open(path, encoding="utf-8") as fh:
            quiz = json.load(fh)
        title = quiz.get("title", "Квиз дня")
        api(token, "sendMessage", {"chat_id": chat_id, "text": f"🐍 {title}\nОтветь на {len(quiz['questions'])} вопросов:"})
        for q in quiz["questions"]:
            params = {
                "chat_id": chat_id,
                "question": q["question"],
                "options": q["options"],
                "type": "quiz",
                "correct_option_id": q["correct"],
                "is_anonymous": False,
            }
            if q.get("explanation"):
                params["explanation"] = q["explanation"]
            api(token, "sendPoll", params)
        print(f"Sent quiz from {path}")


if __name__ == "__main__":
    main()
