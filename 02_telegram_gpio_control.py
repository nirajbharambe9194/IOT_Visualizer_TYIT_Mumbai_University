"""
Practical 2: Control Raspberry Pi GPIO pins via a Telegram bot.

Setup on the Raspberry Pi:
    pip install python-telegram-bot RPi.GPIO --break-system-packages

Getting a bot token:
    1. In Telegram, message @BotFather
    2. Send /newbot and follow the prompts
    3. Copy the token it gives you into BOT_TOKEN below (or set the
       TELEGRAM_BOT_TOKEN environment variable instead of hardcoding it)

Run:
    python3 telegram_gpio_control.py

Then message your bot on Telegram:
    /start          - shows available commands
    /led_on         - turns the LED on GPIO17 on
    /led_off        - turns it off
    /status         - reports the current pin state
"""

import os
import logging
import RPi.GPIO as GPIO
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "PASTE_YOUR_BOT_TOKEN_HERE")
LED_PIN = 17

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.output(LED_PIN, GPIO.LOW)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Raspberry Pi GPIO control bot\n\n"
        "/led_on - turn the LED on\n"
        "/led_off - turn the LED off\n"
        "/status - check current state"
    )


async def led_on(update: Update, context: ContextTypes.DEFAULT_TYPE):
    GPIO.output(LED_PIN, GPIO.HIGH)
    log.info("LED turned ON by chat_id=%s", update.effective_chat.id)
    await update.message.reply_text("LED is now ON")


async def led_off(update: Update, context: ContextTypes.DEFAULT_TYPE):
    GPIO.output(LED_PIN, GPIO.LOW)
    log.info("LED turned OFF by chat_id=%s", update.effective_chat.id)
    await update.message.reply_text("LED is now OFF")


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    state = GPIO.input(LED_PIN)
    await update.message.reply_text(f"LED is currently {'ON' if state else 'OFF'}")


def main():
    if BOT_TOKEN == "PASTE_YOUR_BOT_TOKEN_HERE":
        raise SystemExit(
            "Set your bot token first: either edit BOT_TOKEN in this file, "
            "or run with TELEGRAM_BOT_TOKEN=xxxx python3 telegram_gpio_control.py"
        )
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("led_on", led_on))
    app.add_handler(CommandHandler("led_off", led_off))
    app.add_handler(CommandHandler("status", status))

    try:
        log.info("Bot starting - press Ctrl+C to stop")
        app.run_polling()
    finally:
        GPIO.cleanup()


if __name__ == "__main__":
    main()
