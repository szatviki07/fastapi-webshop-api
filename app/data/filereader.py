import json
from typing import Dict, Any, List

from pathlib import Path # a konvertalashoz

'''
Útmutató a féjl használatához:

Felhasználó adatainak lekérdezése:

user_id = 1
user = get_user_by_id(user_id)
print(f"Felhasználó adatai: {user}")

Felhasználó kosarának tartalmának lekérdezése:

user_id = 1
basket = get_basket_by_user_id(user_id)
print(f"Felhasználó kosarának tartalma: {basket}")

Összes felhasználó lekérdezése:

users = get_all_users()
print(f"Összes felhasználó: {users}")

Felhasználó kosarában lévő termékek összárának lekérdezése:

user_id = 1
total_price = get_total_price_of_basket(user_id)
print(f"A felhasználó kosarának összára: {total_price}")

Hogyan futtasd?

Importáld a függvényeket a filereader.py modulból:

from filereader import (
    get_user_by_id,
    get_basket_by_user_id,
    get_all_users,
    get_total_price_of_basket
)

 - Hiba esetén ValuErrort kell dobni, lehetőség szerint ezt a 
   kliens oldalon is jelezni kell.

'''

# A JSON fájl elérési útja
# JSON_FILE_PATH = ""  -> tehat itt is 'kette osztjuk'
USERS_FILE_PATH = "data/users.json"
DATA_FILE_PATH = "data/data.json"

def load_json(path: str) -> Dict[str, Any]:
    try:
        file_path = Path(path)
        # ha nem leteznek a json fileok
        if not file_path.exists():
            if path == DATA_FILE_PATH:
                return {"Baskets": []}
            elif path == USERS_FILE_PATH:
                return {"Users": []}
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise ValueError("Hiba a json fajl beolvasasakor!")

def get_user_by_id(user_id: int) -> Dict[str, Any]:
    data = load_json(USERS_FILE_PATH)
    users = data.get("Users", [])
    for user in users:
        if user["id"] == user_id:
            return user
    raise ValueError("Nincs user ezzel az id-vel!")

def get_basket_by_user_id(user_id: int) -> List[Dict[str, Any]]:
    data = load_json(DATA_FILE_PATH)
    baskets = data.get("Baskets", [])
    for basket in baskets:
        if basket["user_id"] == user_id:
            return basket["items"]
    raise ValueError("Nincs kosar ezzel a felhasznaloval!")

def get_all_users() -> List[Dict[str, Any]]:
    data = load_json(USERS_FILE_PATH)
    return data.get("Users", [])

def get_total_price_of_basket(user_id: int) -> float:
    data = load_json(DATA_FILE_PATH)
    baskets = data.get("Baskets", [])
    for basket in baskets:
        if basket["user_id"] == user_id:
            sum = 0.0
            for item in basket["items"]:
                price = item.get("price", 0)
                quantity = item.get("quantity", 0)
                sum += price * quantity
            return sum
    raise ValueError("Nincs kosar ezzel a felhasznaloval!")