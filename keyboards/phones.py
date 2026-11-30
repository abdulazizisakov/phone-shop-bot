from telegram import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def get_brand_keyboard(brands: list[str]) -> InlineKeyboardMarkup:
    buttons = []
    for brand in brands:
        buttons.append(
            [InlineKeyboardButton(text=brand, callback_data=f"brand:{brand}")]
        )

    buttons.append([InlineKeyboardButton(text="Yopish", callback_data="close")])

    return InlineKeyboardMarkup(inline_keyboard=buttons)


def get_phones_keyboard(phones: list[dict]) -> InlineKeyboardMarkup:
    buttons = []
    for phone in phones:
        buttons.append(
            [
                InlineKeyboardButton(
                    text=phone["model"], callback_data=f"phone:{phone['id']}"
                )
            ]
        )

    buttons.append([InlineKeyboardButton(text="Yopish", callback_data="close")])

    return InlineKeyboardMarkup(inline_keyboard=buttons)


def get_phone_keyboard(phone: dict) -> InlineKeyboardMarkup:
    buttons = [
        [
            InlineKeyboardButton(
                text="Sotib Olish", callback_data=f"buy:{phone['id']}"
            ),
            InlineKeyboardButton(text="Yopish", callback_data="close"),
        ]
    ]

    return InlineKeyboardMarkup(inline_keyboard=buttons)
