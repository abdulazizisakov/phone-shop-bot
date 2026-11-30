from telegram import InlineKeyboardMarkup, InlineKeyboardButton

from database.phones import get_phones_by_id


def get_orders_keyboard(orders: list[dict]) -> InlineKeyboardMarkup:
    buttons = []
    for order in orders:
        phone = get_phones_by_id(order["phone_id"])

        buttons.append(
            [
                InlineKeyboardButton(
                    text=f"{phone['model']}: {phone['price']:,.2f} so'm",
                    callback_data=f"phone:{phone['id']}",
                )
            ]
        )

    return InlineKeyboardMarkup(inline_keyboard=buttons)
