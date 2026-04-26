import logging
logger = logging.getLogger(__name__)


from pydantic import BaseModel
from typing import Literal

class Player(BaseModel):
    name: str
    age: str #int
    height: str #float
    position: str #Literal[1, 2]
    leg: str #Literal['right', "left"]
    number: str #int



class Club(BaseModel):
        league: str
        name: str
        city: str
        stadium: str
        position:str #int

if __name__ == "__main__":
    d1 = {'name': 'Ronaldo', 'height': 1.85, 'position': 1, 'leg': 'right', 'number': 7}
    d2 = {'name': 'Messi', 'height': 1.70, 'position': 1, 'leg': 'left', 'number': 10}
    d3 = {'name': 'De Gea', 'height': 1.899, 'position': 2, 'leg': 'right', 'number': 1}

    p1 = Player(**d1)
    p2 = Player(**d2)
    p3 = Player(**d3)
    print(p1)
    print(p2)
    print(p3)

    c1 = {'league': 'LaLiga', 'name': 'Barcelona', 'city': 'Barcelona', 'stadium': 'Spotify Arena', 'position_in_liga': 1}
    c2 = {'league': 'Premier league', 'name': 'Manchester United', 'city': 'Manchester', 'stadium': 'Old Trafford', 'position_in_liga': 5}
    c3 = {'league': 'Serie A', 'name': 'Juventus', 'city': 'Turin', 'stadium': 'Stadium', 'position_in_liga': 14}

    l1 = Club(**c1)
    l2 = Club(**c2)
    l3 = Club(**c3)
    print(l1)
    print(l2)
    print(l3)


    








 # Клуб :
#    ліга, назва, місто, стадіон, місце в лізі

# 2. Футболіст:
# Прізвище та ім'я, позиція, ігровий номер, зріст, робоча нога
