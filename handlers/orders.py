from telegram import Update
from telegram.ext import CallbackContext

from database.phones import get_phones_by_id
from database.orders import create_order, get_orders
from keyboards.orders import get_orders_keyboard


def handle_buy(update: Update, context: CallbackContext) -> None:
    data = update.callback_query.data
    phone_id = data.split(":")[1]

    phone = get_phones_by_id(int(phone_id))

    create_order(update.callback_query.message.chat, phone)

    update.callback_query.answer("Zakaz yubildi, tez orada admin aloqa chiqadi")
    update.callback_query.message.delete()
    update.callback_query.message.reply_text("zakazlaringizdan korishingiz mumkin")


def handle_get_orders(update: Update, context: CallbackContext) -> None:
    orders = get_orders(update.message.chat)

    update.message.reply_text(
        text="hamma zakazlaringiz", reply_markup=get_orders_keyboard(orders)
    )
