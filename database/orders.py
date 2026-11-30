from uuid import uuid1

from telegram import Chat

from .db import read_data, write_data


def create_order(chat: Chat, phone: dict):
    orders = read_data("orders.json")

    orders.append(
        {
            "id": str(uuid1()),
            "user_tg_id": chat.id,
            "user_name": chat.full_name,
            "phone_id": phone["id"],
        }
    )

    write_data("orders.json", orders)
