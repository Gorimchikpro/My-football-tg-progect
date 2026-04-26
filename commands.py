import logging
logger = logging.getLogger(__name__)

from aiogram.filters import Command
from aiogram.types.bot_command import BotCommand



START = "start"
ADD = "add"
INFO = "info"
SHOW = "show"
SEARCH = "search"  


START_COMMAND = Command(START)
ADD_COMMAND = Command(ADD)
INFO_COMMAND = Command(INFO)
SHOW_COMMAND = Command(SHOW)
SEARCH_COMMAND = Command(SEARCH) 


START_COMMAND_BOT = BotCommand(command=START, description="почати розмову")
ADD_COMMAND_BOT = BotCommand(command=ADD, description="Додати футболіста/команду")
INFO_COMMAND_BOT = BotCommand(command=INFO, description="дізнатися про бота")
SHOW_COMMAND_BOT = BotCommand(command=SHOW, description="Показати гравців")
SEARCH_COMMAND_BOT = BotCommand(command=SEARCH, description="Пошук") 


bot_command_list = [START_COMMAND_BOT,ADD_COMMAND_BOT,INFO_COMMAND_BOT,SHOW_COMMAND_BOT,SEARCH_COMMAND_BOT]