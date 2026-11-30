from telegram.ext import (
    Dispatcher,
    CommandHandler,
    MessageHandler,
    Filters,
    CallbackQueryHandler,
)

from .start import (
    handle_start,
    handle_settings,
    handle_lang_settings,
    handle_change_lang,
    handle_curr_settings,
    handle_change_curr,
)
from .phones import handle_brand, handle_phone, handle_close
from .orders import handle_buy, handle_get_orders


def add_command_handlers(dispatcher: Dispatcher) -> None:
    dispatcher.add_handler(
        handler=CommandHandler(command="start", callback=handle_start)
    )


def add_message_handlers(dispatcher: Dispatcher) -> None:
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("Zakazlarim"), callback=handle_get_orders
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("Sozlamalar"), callback=handle_settings
        )
    )


def add_callback_query_handlers(dispatcher: Dispatcher) -> None:
    dispatcher.add_handler(
        handler=CallbackQueryHandler(callback=handle_brand, pattern="brand:")
    )
    dispatcher.add_handler(
        handler=CallbackQueryHandler(callback=handle_phone, pattern="phone:")
    )
    dispatcher.add_handler(
        handler=CallbackQueryHandler(callback=handle_close, pattern="close")
    )
    dispatcher.add_handler(
        handler=CallbackQueryHandler(callback=handle_buy, pattern="buy:")
    )
    dispatcher.add_handler(
        handler=CallbackQueryHandler(
            callback=handle_change_lang, pattern="settings:lang:"
        )
    )
    dispatcher.add_handler(
        handler=CallbackQueryHandler(
            callback=handle_lang_settings, pattern="settings:lang"
        )
    )
    dispatcher.add_handler(
        handler=CallbackQueryHandler(
            callback=handle_change_curr, pattern="settings:curr:"
        )
    )
    dispatcher.add_handler(
        handler=CallbackQueryHandler(
            callback=handle_curr_settings, pattern="settings:curr"
        )
    )


__all__ = [
    "add_command_handlers",
    "add_message_handlers",
    "add_callback_query_handlers",
]
