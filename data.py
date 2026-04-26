import logging
logger = logging.getLogger(__name__)



import json





source_file_path = 'main_data.json'


def open_read(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            logger.info("відкриваємо файл")
            data = json.load(file)
    except FileNotFoundError:
        logger.info("Файл не знайдено")
        data = {}
    return data

def registration(user_id, file_path=source_file_path):
    user_id = str(user_id)
    logger.info("реєстрація")
    data = open_read(file_path)
    if user_id not in data:
        data[user_id] = {}
        with open( file_path, "w", encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii = False, indent=4)
        return True
    return False
    

def add_footballplayer(user_id, player_data, file_path=source_file_path):
    user_id = str(user_id)
    logger.info("додаємо футболіста")
    data = open_read(file_path)
    if user_id not in data:
        data[user_id] = {}
    if "players" not in data[user_id]:
        data[user_id]["players"] = []
    data[user_id]["players"].append(player_data.model_dump())
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)





def add_club(user_id, club_data, file_path=source_file_path):
    user_id = str(user_id)
    logger.info("додаємо клуб")
    data = open_read(file_path)
    if user_id not in data:
        data[user_id] = {}
    if "clubs" not in data[user_id]:
        data[user_id]["clubs"] = []
    data[user_id]["clubs"].append(club_data.model_dump())
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)





def show_players(user_id, file_path=source_file_path):
    user_id = str(user_id)
    data = open_read(file_path)
    if user_id in data:
        players = data[user_id].get("players")
        if players:
            show = ""
            for i in players:
                show += (f"\n⚽️ {i['name']} "f"👴 {i['age']} "f"📏 {i['height']} "f"🎯 {i['position']} "f"🦵 {i['leg']} "f"🔢 {i['number']}\n")
            return show.strip()
    return None


def search_player(user_id, find_name, file_path=source_file_path):
    user_id = str(user_id)
    data = open_read(file_path)
    for player in data[user_id]['players']:
        if find_name.lower() in player['name'].lower():
            return (f"\n⚽️ {player['name']} "f"👴 {player['age']} "f"📏 {player['height']} "f"🎯 {player['position']} "f"🦵 {player['leg']} "f"🔢 {player['number']}")
    return None


def show_clubs(user_id, file_path=source_file_path):
    user_id = str(user_id)
    data = open_read(file_path)
    if user_id in data:
        clubs = data[user_id].get("clubs")
        if clubs:
            show = ""
            for i in clubs:
                show += (f"\n🏟 {i['name']} "f"🏆 {i['league']}\n"f"🌆 {i['city']} "f"🏠 {i['stadium']} "f"📊 {i['position']}\n")
            return show.strip()
    return None


def search_club(user_id, find_name, file_path=source_file_path):
    user_id = str(user_id)
    data = open_read(file_path)
    for club in data[user_id]['clubs']:
        if find_name.lower() in club['name'].lower():
            return (f"\n🏟 {club['name']} 🏆 {club['league']}\n"f"🌆 {club['city']} 🏠 {club['stadium']} 📊 {club['position']}")
    return None





def edit_player(user_id, find_name, player_data, file_path=source_file_path):
    user_id = str(user_id)
    logger.info("редагуємо футболіста")
    data = open_read(file_path)
    if user_id not in data:
        return None
    for player in data[user_id]["players"]:
        if find_name.lower() in player["name"].lower():
            data[user_id]["players"].remove(player)
            data[user_id]["players"].append(player_data.model_dump())
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            return True
    return None






def edit_club(user_id, find_name, club_data, file_path=source_file_path):
    user_id = str(user_id)
    logger.info("редагуємо клуб")
    data = open_read(file_path)
    if user_id not in data:
        return None
    for club in data[user_id]["clubs"]:
        if find_name.lower() in club["name"].lower():
            data[user_id]["clubs"].remove(club)
            data[user_id]["clubs"].append(club_data.model_dump())
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            return True
    return None




def delete_player(user_id, find_name, file_path=source_file_path):
    user_id = str(user_id)
    data = open_read(file_path)
    for player in data[user_id]["players"]:
        if find_name.lower() in player["name"].lower():
            data[user_id]["players"].remove(player)
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            return True
    return None

def delete_club(user_id, find_name, file_path=source_file_path):
    user_id = str(user_id)
    data = open_read(file_path)
    for club in data[user_id]["clubs"]:
        if find_name.lower() in club["name"].lower():
            data[user_id]["clubs"].remove(club)
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            return True
    return None


"""
вивести гравців/клуби
пошук
редагування 
останні додані
фільтрувати

"""