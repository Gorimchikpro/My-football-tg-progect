import logging

logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
        handlers=[
            logging.FileHandler("project_logger.log", mode="w", encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

logger = logging.getLogger(__name__)

from config import TOKEN
import asyncio
import sys
from aiogram import Bot, Dispatcher, html, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import Message
from commands import START_COMMAND, ADD_COMMAND, bot_command_list, INFO_COMMAND, SHOW_COMMAND
from keyboards import keyboards_foot_or_club, reply_remove, keyboards_show_foot_or_club, main_menu_keyboard, keyboards_search_menu
from data import registration, add_club, add_footballplayer, show_players, search_player, show_clubs, search_club, delete_player, delete_club
from aiogram.fsm.context import FSMContext
from states import AddPlayerForm, AddClubForm, FindPlayer, FindClub, EditPlayerForm, EditClubForm
from models import Player, Club
from pydantic import ValidationError


dp = Dispatcher()


async def delete_prev(message: Message, state: FSMContext):
    await message.delete()
    data = await state.get_data()
    if "last_bot_msg_id" in data:
        try:
            await message.bot.delete_message(message.chat.id, data["last_bot_msg_id"])
        except:
            pass


@dp.message(START_COMMAND)
async def command_start_handler(message: Message) -> None:
    logger.info("Старт")
    registration(user_id=str(message.from_user.id))
    await message.answer(f"Hello, {html.bold(message.from_user.full_name)}! Обери, що ти хочеш зробити:", reply_markup=main_menu_keyboard())


@dp.message(INFO_COMMAND)
async def info(message):
    logger.info("Інформація")
    await message.answer("This is info.")


@dp.message(SHOW_COMMAND)
async def info(message):
    logger.info("Інформація")
    await message.answer("Обери, що ти хочеш зробити:", reply_markup=keyboards_show_foot_or_club())


@dp.message(F.text == "Show players")
async def show_pl(message: Message, state: FSMContext):
    await state.clear()
    user_data = show_players(str(message.from_user.id))
    if not user_data:
        await message.answer("У вас не має доданих гравців")
        return
    await message.answer("Ось тут список гравців")
    await message.answer(user_data)

@dp.message(F.text == "Find player")
async def find_player(message: Message, state: FSMContext):
    await state.clear()
    bot_msg = await message.answer("Введи iмя футболiста: ")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    logger.info("пошук гравця")
    await state.set_state(FindPlayer.player_find_name)


@dp.message(F.text == "Додати")
async def add_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Обери:", reply_markup=keyboards_foot_or_club())

@dp.message(F.text == "Шукати")
async def search_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Обери:", reply_markup=keyboards_search_menu())

@dp.message(F.text == "Додатково")
async def show_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Обери:", reply_markup=keyboards_show_foot_or_club())


@dp.message(ADD_COMMAND)
async def add(message):
    logger.info("додати когось")
    await message.answer("Обери, що ти хочеш додати:", reply_markup=keyboards_foot_or_club())


@dp.message(F.text == "Edit player")
async def edit_player_start(message: Message, state: FSMContext):
    await state.clear()
    bot_msg = await message.answer("Імя гравця:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditPlayerForm.player_find_name)

@dp.message(EditPlayerForm.player_find_name)
async def edit_player_find(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(find_name=message.text)
    bot_msg = await message.answer("Нове імя:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditPlayerForm.player_name)

@dp.message(EditPlayerForm.player_name)
async def edit_player_name(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(name=message.text)
    bot_msg = await message.answer("Вік:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditPlayerForm.player_age)

@dp.message(EditPlayerForm.player_age)
async def edit_player_age(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(age=message.text)
    bot_msg = await message.answer("Зріст:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditPlayerForm.player_height)

@dp.message(EditPlayerForm.player_height)
async def edit_player_height(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(height=message.text)
    bot_msg = await message.answer("Позиція:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditPlayerForm.player_position)

@dp.message(EditPlayerForm.player_position)
async def edit_player_position(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(position=message.text)
    bot_msg = await message.answer("Нога:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditPlayerForm.player_leg)

@dp.message(EditPlayerForm.player_leg)
async def edit_player_leg(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(leg=message.text)
    bot_msg = await message.answer("Номер:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditPlayerForm.player_number)

@dp.message(EditPlayerForm.player_number)
async def edit_player_number(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(number=message.text)
    my_player = await state.get_data()
    find_name = my_player.pop("find_name")
    my_player.pop("last_bot_msg_id", None)
    try:
        delete_player(user_id=str(message.from_user.id), find_name=find_name)
        player = Player(**my_player)
        add_footballplayer(user_id=str(message.from_user.id), player_data=player)
        await message.answer("Інформацію збережено!", reply_markup=main_menu_keyboard())
    except ValidationError as e:
        logger.info(f"Error: {e}")
        await message.answer("error")
    await state.clear()


@dp.message(F.text == "Edit club")
async def edit_club_start(message: Message, state: FSMContext):
    await state.clear()
    bot_msg = await message.answer("Назва клубу:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditClubForm.club_find_name)

@dp.message(EditClubForm.club_find_name)
async def edit_club_find(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(find_name=message.text)
    bot_msg = await message.answer("Нова назва:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditClubForm.club_name)

@dp.message(EditClubForm.club_name)
async def edit_club_name(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(name=message.text)
    bot_msg = await message.answer("Ліга:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditClubForm.club_league)

@dp.message(EditClubForm.club_league)
async def edit_club_league(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(league=message.text)
    bot_msg = await message.answer("Місто:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditClubForm.club_city)

@dp.message(EditClubForm.club_city)
async def edit_club_city(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(city=message.text)
    bot_msg = await message.answer("Стадіон:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditClubForm.club_stadium)

@dp.message(EditClubForm.club_stadium)
async def edit_club_stadium(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(stadium=message.text)
    bot_msg = await message.answer("Позиція в лізі:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(EditClubForm.club_position_in_league)

@dp.message(EditClubForm.club_position_in_league)
async def edit_club_position(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(position=message.text)
    my_club = await state.get_data()
    find_name = my_club.pop("find_name")
    my_club.pop("last_bot_msg_id", None)
    try:
        delete_club(user_id=str(message.from_user.id), find_name=find_name)
        club_obj = Club(**my_club)
        add_club(user_id=str(message.from_user.id), club_data=club_obj)
        await message.answer("Інформацію збережено!", reply_markup=main_menu_keyboard())
    except ValidationError as e:
        logger.info(f"Error: {e}")
        await message.answer("error")
    await state.clear()


@dp.message(F.text == "Add player")
async def foot(message: Message, state: FSMContext):
    await state.clear()
    bot_msg = await message.answer("Введи ім`я футболіста.", reply_markup=reply_remove)
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddPlayerForm.player_name)


@dp.message(F.text == "Add club")
async def club(message: Message, state: FSMContext):
    await state.clear()
    logger.info("додати клуб")
    bot_msg = await message.answer("Введи назву клуба.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddClubForm.club_name)


@dp.message(F.text == "Show clubs")
async def show_cl(message: Message, state: FSMContext):
    await state.clear()
    user_data = show_clubs(str(message.from_user.id))
    if not user_data:
        await message.answer("У вас немає доданих клубів")
        return
    await message.answer(user_data)


@dp.message(F.text == "Find club")
async def find_club(message: Message, state: FSMContext):
    await state.clear()
    bot_msg = await message.answer("Введи назву клубу:")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(FindClub.club_find_name)


@dp.message(FindClub.club_find_name)
async def find_club_name(message: Message, state: FSMContext):
    await delete_prev(message, state)
    club = search_club(find_name=message.text, user_id=str(message.from_user.id))
    if club is None:
        await message.answer("Немає такого клуб")
    else:
        await message.answer(club)
    await state.clear()


@dp.message(FindPlayer.player_find_name)
async def find_name(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("знайшли гравця")
    find_name = message.text
    player = search_player(find_name=find_name, user_id=str(message.from_user.id))
    if player == None:
        await message.answer("Нема такого гравця")
    else:
        await message.answer(player)


@dp.message(AddPlayerForm.player_name)
async def foot_name(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("додали футболімста")
    await state.update_data(name=message.text)
    bot_msg = await message.answer("Введи вік футболіста.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddPlayerForm.player_age)

@dp.message(AddPlayerForm.player_age)
async def foot_age(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("вік фут")
    await state.update_data(age=message.text)
    bot_msg = await message.answer("Введи зріст футболіста.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddPlayerForm.player_height)

@dp.message(AddPlayerForm.player_height)
async def foot_height(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("висота")
    await state.update_data(height=message.text)
    bot_msg = await message.answer("Введи позицію футболіста.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddPlayerForm.player_position)

@dp.message(AddPlayerForm.player_position)
async def foot_position(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("позиція")
    await state.update_data(position=message.text)
    bot_msg = await message.answer("Введи робочу ногу футболіста.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddPlayerForm.player_leg)

@dp.message(AddPlayerForm.player_leg)
async def foot_leg(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("робоча нога")
    await state.update_data(leg=message.text)
    bot_msg = await message.answer("Введи номер футболіста.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddPlayerForm.player_number)

@dp.message(AddPlayerForm.player_number)
async def foot_numuver(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("номер")
    await state.update_data(number=message.text)
    my_player = await state.get_data()
    my_player.pop("last_bot_msg_id", None)
    logger.info(f"my_plaayer:{my_player}")
    try:
        logger.info("зберігаєжмо інфу про футболіста")
        player = Player(**my_player)
        logger.info(f"player: {player}")
        add_footballplayer(user_id=str(message.from_user.id), player_data=player)
        await message.answer("Інформацію збережено!", reply_markup=main_menu_keyboard())
    except ValidationError as e:
        logger.info(f"Error: {e}")
        await message.answer("erorr")
        logger.info("помилка")
    await state.clear()


@dp.message(AddClubForm.club_name)
async def club_name(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("імя клубу")
    await state.update_data(name=message.text)
    bot_msg = await message.answer("Введи лігу клубу.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddClubForm.club_league)

@dp.message(AddClubForm.club_league)
async def club_league(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("ліга")
    await state.update_data(league=message.text)
    bot_msg = await message.answer("Введи місто клубу.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddClubForm.club_city)

@dp.message(AddClubForm.club_city)
async def club_city(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("міто, в якмц цей клуб")
    await state.update_data(city=message.text)
    bot_msg = await message.answer("Введи стадіон клубу.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddClubForm.club_stadium)

@dp.message(AddClubForm.club_stadium)
async def club_stadium(message: Message, state: FSMContext):
    await delete_prev(message, state)
    logger.info("стадіон клуба")
    await state.update_data(stadium=message.text)
    bot_msg = await message.answer("Введи позицію клубу в лізі.")
    await state.update_data(last_bot_msg_id=bot_msg.message_id)
    await state.set_state(AddClubForm.club_position_in_league)

@dp.message(AddClubForm.club_position_in_league)
async def club_position(message: Message, state: FSMContext):
    await delete_prev(message, state)
    await state.update_data(position=message.text)
    my_club = await state.get_data()
    my_club.pop("last_bot_msg_id", None)
    logging.info(f"my_club {my_club}")
    try:
        club_obj = Club(**my_club)
        add_club(user_id=message.from_user.id, club_data=club_obj)
        await message.answer("Інформацію збережено!", reply_markup=main_menu_keyboard())
    except ValidationError as e:
        await message.answer("error")
    await state.clear()


@dp.message()
async def echo_handler(message: Message) -> None:
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Nice try!")

async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await bot.set_my_commands([com for com in bot_command_list])
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())