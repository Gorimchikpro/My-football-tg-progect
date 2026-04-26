import logging
logger = logging.getLogger(__name__)


from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from aiogram.types import KeyboardButton, ReplyKeyboardRemove



reply_remove = ReplyKeyboardRemove()


def main_menu_keyboard():
    builder = ReplyKeyboardBuilder()
    buttons = ["Додати", "Шукати", "Додатково"]
    for but in buttons:
        builder.add(KeyboardButton(text=but))
    builder.adjust(3)
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=False, input_field_placeholder="Оберіть дію...")

def keyboards_foot_or_club():
    builder = ReplyKeyboardBuilder()
    buttons = ["Add player", "Add club"]
    for but in buttons:
        builder.add(KeyboardButton(text=but))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=False, input_field_placeholder="Оберіть дію...")


def keyboards_show_foot_or_club():
    builder = ReplyKeyboardBuilder()
    buttons = ["Show players", "Show clubs", "Find player", "Find club", "Edit player"]
    for but in buttons:
        builder.add(KeyboardButton(text=but))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=False, input_field_placeholder="Оберіть дію...")


def keyboards_search_menu():
    builder = ReplyKeyboardBuilder()
    buttons = ["Find player", "Find club"]
    for but in buttons:
        builder.add(KeyboardButton(text=but))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=False, input_field_placeholder="Оберіть дію...")




def keyboards_show_menu():
    builder = ReplyKeyboardBuilder()
    buttons = ["Show players", "Show clubs"]
    for but in buttons:
        builder.add(KeyboardButton(text=but))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=False, input_field_placeholder="Оберіть дію...")


# def find_or_show_or_edit():
#     week_days = ["Monday", "Tuesday", "Wednesday","Thursday", "Friday", "Saturday", "Sunday"]
#     builder = InlineKeyboardBuilder()
#     for day in week_days:
#         builder.button(text=day, callback_data=f"day_{day.lower()}")

#     builder.adjust(2, repeat=True)
#     return builder.as_markup()