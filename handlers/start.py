from telegram import Update
from telegram.ext import CallbackContext

from database.phones import get_brands
from keyboards.menu import (
    get_menu_keyboard,
    get_settings_keyboard,
    get_settings_lang_keyboard,
    get_settings_curr_keyboard,
)
from keyboards.phones import get_brand_keyboard


def handle_start(update: Update, context: CallbackContext) -> None:
    context.chat_data["settings"] = {
        "lang": "uzbek",
        "curr": "UZS",
    }
    brands = get_brands()

    update.message.reply_html(
        text="Salom xush kelibsiz",
        reply_markup=get_menu_keyboard(brands),
    )

    update.message.reply_html(
        text="Brand tanlang",
        reply_markup=get_brand_keyboard(brands),
    )


def handle_settings(update: Update, context: CallbackContext) -> None:
    settings = context.chat_data["settings"]

    update.message.reply_html(
        text="Sozlamalar",
        reply_markup=get_settings_keyboard(),
    )


def handle_lang_settings(update: Update, context: CallbackContext) -> None:
    settings = context.chat_data["settings"]

    update.callback_query.message.reply_html(
        text="Tilni ozgartish",
        reply_markup=get_settings_lang_keyboard(settings),
    )


def handle_change_lang(update: Update, context: CallbackContext) -> None:
    settings = context.chat_data["settings"]

    lang = update.callback_query.data.split(":")[2]

    settings["lang"] = lang

    update.callback_query.message.delete()

    update.callback_query.message.reply_html(
        text="Tilni ozgartish",
        reply_markup=get_settings_lang_keyboard(settings),
    )


def handle_curr_settings(update: Update, context: CallbackContext) -> None:
    settings = context.chat_data["settings"]

    update.callback_query.message.reply_html(
        text="Valyutani ozgartish",
        reply_markup=get_settings_curr_keyboard(settings),
    )


def handle_change_curr(update: Update, context: CallbackContext) -> None:
    settings = context.chat_data["settings"]

    curr = update.callback_query.data.split(":")[2]

    settings["curr"] = curr

    update.callback_query.message.delete()

    update.callback_query.message.reply_html(
        text="Valyutani ozgartish",
        reply_markup=get_settings_curr_keyboard(settings),
    )
