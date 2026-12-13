"""Bale bot: /start shows an inline button that opens the Mini App."""
import logging
import os
import sys

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes, ExtBot

# Read settings from environment variables (never hard-code the token).
BOT_TOKEN = os.getenv("BALE_TOKEN", "").strip()
WEBAPP_URL = os.getenv("WEBAPP_URL", "").strip()  # e.g. https://example.com/webapp/index.html

logging.basicConfig(format="%(asctime)s %(levelname)s %(name)s: %(message)s", level=logging.INFO)
# httpx logs full request URLs, and those contain the bot token.
logging.getLogger("httpx").setLevel(logging.WARNING)
log = logging.getLogger("bale-bot")


class BaleBot(ExtBot):
    """Bale has no deleteWebhook method; it removes a webhook via setWebhook(url="")."""

    async def delete_webhook(self, *args, **kwargs) -> bool:
        return await self.set_webhook(url="")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = InlineKeyboardMarkup(
        [[InlineKeyboardButton("🖥 مشاهده خدمات", web_app=WebAppInfo(url=WEBAPP_URL))]]
    )
    await update.effective_message.reply_text(
        "سلام! برای مشاهده خدمات سرور و استورج، دکمه زیر را بزنید.",
        reply_markup=keyboard,
    )


async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    log.error("Error while handling an update", exc_info=context.error)


def build_application(token: str, api_root: str = "https://tapi.bale.ai") -> Application:
    bot = BaleBot(
        token=token,
        base_url=f"{api_root}/bot",
        base_file_url=f"{api_root}/file/bot",
    )
    app = Application.builder().bot(bot).build()
    app.add_handler(CommandHandler("start", start))
    app.add_error_handler(on_error)
    return app


def main() -> None:
    if not BOT_TOKEN:
        sys.exit("BALE_TOKEN is not set.")
    if not WEBAPP_URL.startswith("https://"):
        sys.exit("WEBAPP_URL must be set to an https:// address.")
    log.info("Bot is running. Press Ctrl+C to stop.")
    build_application(BOT_TOKEN).run_polling(poll_interval=1.0)


if __name__ == "__main__":
    main()
