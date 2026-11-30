from uuid import uuid1

from telegram import Chat

from .db import read_data, write_data


def get_orders(chat: Chat) -> list[dict]:
    orders = read_data("orders.json")

    result = []
    for order in orders:
        if order["user_tg_id"] == chat.id:
            result.append(order)

    return result


def create_order(chat: Chat, phone: dict):
    orders = read_data("orders.json")

    orders.append(
        {
            "id": str(uuid1()),
            "user_tg_id": chat.id,
            "user_name": chat.full_name,
            "phone_id": phone["id"],
            "status": "panding",
        }
    )

    write_data("orders.json", orders)


def udpate_order(order_id: str, status: str):
    orders = read_data("orders.json")

    order = None
    for o in orders:
        if ["id"] == order_id:
            order = o

    order["status"] = status

    write_data("orders.json", orders)
