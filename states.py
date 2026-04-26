import logging
logger = logging.getLogger(__name__)

from aiogram.fsm.state import State, StatesGroup


class AddPlayerForm(StatesGroup):
    logger.info("Відбуваєьтся взаємодія з класом AddPlayerForm")
    player_name = State()
    player_age = State()
    player_height = State()
    player_position = State()
    player_leg = State()
    player_number = State()

class AddClubForm(StatesGroup):
    club_league = State()
    club_name = State()
    club_city = State()
    club_stadium = State()
    club_position_in_league = State()

class FindPlayer(StatesGroup):
    player_find_name = State()

class FindClub(StatesGroup):
    club_find_name = State()



class EditPlayerForm(StatesGroup):
    player_find_name = State()
    player_name = State()
    player_age = State()
    player_height = State()
    player_position = State()
    player_leg = State()
    player_number = State()

class EditClubForm(StatesGroup):
    club_find_name = State()
    club_name = State()
    club_league = State()
    club_city = State()
    club_stadium = State()
    club_position_in_league = State()
