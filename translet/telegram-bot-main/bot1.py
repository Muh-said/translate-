# -*- coding: utf-8 -*-
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
)
from config import BOT_TOKEN
from handlers import start, handle_text


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in {"/", "/health"}:
            self.send_error(404)
            return

        body = json.dumps({"status": "ok", "service": "translet-bot"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, _format, *_args):
        return


def start_health_server():
    port = os.getenv("PORT")
    if not port:
        return None

    server = ThreadingHTTPServer(("0.0.0.0", int(port)), HealthHandler)
    Thread(target=server.serve_forever, daemon=True).start()
    return server


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    print("Tarjimon bot ishga tushdi!!!. To'xtatish uchun Ctrl+C")
    health_server = start_health_server()
    try:
        app.run_polling()
    finally:
        if health_server is not None:
            health_server.shutdown()
            health_server.server_close()


if __name__ == "__main__":
    main()
