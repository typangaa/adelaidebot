"""
Adelaide Bot - Telegram bot for Hong Kong students in Adelaide
Provides information about phone networks, banking, driving licenses, and more.
"""

import logging
import os
import sys
from typing import Optional

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

# Load environment variables
load_dotenv()

# Configure logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def get_required_env(key: str) -> str:
    """Get required environment variable or exit if not found."""
    value = os.getenv(key)
    if not value:
        logger.error(f"Required environment variable {key} is not set!")
        sys.exit(1)
    return value


# Get configuration from environment
MODE = os.getenv("MODE", "dev")
TOKEN = get_required_env("TOKEN")
PORT = int(os.getenv("PORT", "8443"))
HEROKU_APP_NAME = os.getenv("HEROKU_APP_NAME", "")


# ============================================================================
# Command Handlers
# ============================================================================

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /start command."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} started bot")
    await update.message.reply_text(
        "HELLO！歡迎來到Adelaide 2020 開學Group。我係你既AI機器人Alpha"
    )


async def introduction_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /introduction command."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} requested introduction")
    await update.message.reply_text(
        "ADMIN的話：希望大家可以係adelaide建立一個屬於香港人既community。"
    )


async def help_edit_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /helpedit command - provides link to editable spreadsheet."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} requested help edit")
    await update.message.reply_text(
        "https://docs.google.com/spreadsheets/d/1mVco-1T4U_U-0jRJ3A2riHlhAh-wnsx5IWHoyNkBt-w/edit?usp=sharing"
    )


async def phone_network_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /phonenetwork command - provides phone network recommendations."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} requested phone network info")
    await update.message.reply_text(
        "Telstra is recommended;\n"
        "Optus is OK;\n"
        "Vodafone is not recommended"
    )


async def car_faq1_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /carfaq1 command - provides driving license information."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} requested car FAQ 1")
    await update.message.reply_text(
        "首先要去SA Service考左L牌\n"
        "25歲以下要hold L牌一年先可以考P1\n"
        "25歲或以上就半年\n"
        "拎左L牌就可以揾full license driver簽薄儲75個鐘\n"
        "儲夠就可以考P1"
    )


async def banking_faq1_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /bankingfaq1 command - provides banking information."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} requested banking FAQ 1")
    await update.message.reply_text(
        "可以到澳洲後準備好學生證,passport同地址證明就可以walkin銀行開戶\n"
        "CBA ANZ HSBC NAB 各有各好但學生黎講分別不大"
    )


async def banking_faq2_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /bankingfaq2 command - provides TFN information."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} requested banking FAQ 2")
    await update.message.reply_text(
        "開銀行戶口可以唔交tfn\n"
        "但無tfn銀行會扣你47% of interest yield 比ato\n"
        "要自己年底係ATO claim番\n"
        "tfn可以係開戶口之係online banking加返"
    )


async def fx_faq1_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /fxfaq1 command - provides foreign exchange information."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} requested FX FAQ 1")
    await update.message.reply_text(
        "我個人建議用instarem:https://www.instarem.com/invite/8htd9Q. \n"
        "由你香港銀行轉錢到公司香港戶口，公司由佢地澳洲戶口轉錢到你澳洲戶口。\n"
        "𣾀率為即時Bloomberg rate with zero spread;手續費低0.4%;轉錢最快可以一日到帳\n"
        "教學可以參考https://www.finder.com/hk/instarem-money-transfer-ch"
    )


# ============================================================================
# Timer/Alarm Handlers
# ============================================================================

async def alarm(context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send the alarm message when timer expires."""
    job = context.job
    await context.bot.send_message(job.chat_id, text="起身啦!")


async def set_timer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Add a job to the queue."""
    chat_id = update.effective_chat.id

    try:
        # args[0] should contain the time for the timer in seconds
        if not context.args or len(context.args) == 0:
            await update.message.reply_text("Usage: /set <seconds>")
            return

        due = int(context.args[0])

        if due < 0:
            await update.message.reply_text("Sorry we can not go back to future!")
            return

        # Remove old job if exists
        job_removed = remove_job_if_exists(str(chat_id), context)

        # Add new job to queue
        context.job_queue.run_once(alarm, due, chat_id=chat_id, name=str(chat_id))

        text = "Timer successfully set!"
        if job_removed:
            text += " Old timer was replaced."
        await update.message.reply_text(text)

    except (IndexError, ValueError):
        await update.message.reply_text("Usage: /set <seconds>")
        logger.exception("Error setting timer")


def remove_job_if_exists(name: str, context: ContextTypes.DEFAULT_TYPE) -> bool:
    """Remove job with given name. Returns whether job was removed."""
    current_jobs = context.job_queue.get_jobs_by_name(name)
    if not current_jobs:
        return False
    for job in current_jobs:
        job.schedule_removal()
    return True


async def unset(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Remove the job if the user changed their mind."""
    chat_id = update.effective_chat.id
    job_removed = remove_job_if_exists(str(chat_id), context)

    text = "Timer successfully cancelled!" if job_removed else "You have no active timer."
    await update.message.reply_text(text)


# ============================================================================
# Message Handlers
# ============================================================================

async def echo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Echo back text messages."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} sent text message")
    await update.message.reply_text(update.message.text)


async def sticker_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Respond to stickers."""
    user_id = update.effective_user.id
    logger.info(f"User {user_id} sent sticker")
    await update.message.reply_text("👍🏻")


# ============================================================================
# Error Handler
# ============================================================================

async def error_handler(update: Optional[Update], context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log errors caused by updates."""
    logger.error(f"Update {update} caused error {context.error}", exc_info=context.error)


# ============================================================================
# Main Application
# ============================================================================

def main() -> None:
    """Start the bot."""
    logger.info("Starting Adelaide Bot")

    # Create the Application
    application = Application.builder().token(TOKEN).build()

    # Add command handlers
    application.add_handler(CommandHandler("start", start_handler))
    application.add_handler(CommandHandler("introduction", introduction_handler))
    application.add_handler(CommandHandler("helpedit", help_edit_handler))
    application.add_handler(CommandHandler("phonenetwork", phone_network_handler))
    application.add_handler(CommandHandler("carfaq1", car_faq1_handler))
    application.add_handler(CommandHandler("bankingfaq1", banking_faq1_handler))
    application.add_handler(CommandHandler("bankingfaq2", banking_faq2_handler))
    application.add_handler(CommandHandler("fxfaq1", fx_faq1_handler))
    application.add_handler(CommandHandler("set", set_timer))
    application.add_handler(CommandHandler("unset", unset))

    # Add message handlers
    application.add_handler(MessageHandler(filters.Sticker.ALL, sticker_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo_handler))

    # Add error handler
    application.add_error_handler(error_handler)

    # Run the bot based on mode
    if MODE == "dev":
        logger.info("Running in development mode (polling)")
        application.run_polling(allowed_updates=Update.ALL_TYPES)
    elif MODE == "prod":
        logger.info(f"Running in production mode (webhook) on port {PORT}")
        if not HEROKU_APP_NAME:
            logger.error("HEROKU_APP_NAME is required for production mode!")
            sys.exit(1)
        application.run_webhook(
            listen="0.0.0.0",
            port=PORT,
            url_path=TOKEN,
            webhook_url=f"https://{HEROKU_APP_NAME}.herokuapp.com/{TOKEN}",
        )
    else:
        logger.error(f"Invalid MODE: {MODE}. Must be 'dev' or 'prod'")
        sys.exit(1)


if __name__ == "__main__":
    main()
