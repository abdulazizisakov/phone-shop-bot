from telegram import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def get_menu_keyboard(brands: list[str]) -> ReplyKeyboardMarkup:
    buttons = [
        [
            KeyboardButton("Sozlamalar"),
            KeyboardButton("Zakazlarim"),
        ]
    ]

    return ReplyKeyboardMarkup(keyboard=buttons)


def get_settings_keyboard() -> InlineKeyboardMarkup:
    buttons = [
        [
            InlineKeyboardButton(text="Til", callback_data=f"settings:lang"),
            InlineKeyboardButton(text="Valyuta", callback_data=f"settings:curr"),
        ]
    ]

    return InlineKeyboardMarkup(inline_keyboard=buttons)


def get_settings_lang_keyboard(settings: dict) -> InlineKeyboardMarkup:
    selected_lang = settings["lang"]

    buttons = [
        [
            InlineKeyboardButton(
                text="✅ Uzbek" if selected_lang == "uzbek" else "✅ Ingliz",
                callback_data=f"settings:lang:{'uzbek' if selected_lang == 'uzbek' else 'ingliz'}",
            ),
            InlineKeyboardButton(
                text="Uzbek" if selected_lang != "uzbek" else "Ingliz",
                callback_data=f"settings:lang:{'uzbek' if selected_lang != 'uzbek' else 'ingliz'}",
            ),
        ]
    ]

    return InlineKeyboardMarkup(inline_keyboard=buttons)


def get_settings_curr_keyboard(settings: dict) -> InlineKeyboardMarkup:
    curr = settings["curr"]

    buttons = [
        [
            InlineKeyboardButton(
                text="✅ USD" if curr == "USD" else "✅ UZS",
                callback_data=f"settings:curr:{'USD' if curr == 'USD' else 'UZS'}",
            ),
            InlineKeyboardButton(
                text="USD" if curr != "USD" else "UZS",
                callback_data=f"settings:curr:{'USD' if curr != 'USD' else 'UZS'}",
            ),
        ]
    ]

    return InlineKeyboardMarkup(inline_keyboard=buttons)
