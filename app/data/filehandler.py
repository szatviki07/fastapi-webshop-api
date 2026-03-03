import json
from typing import Dict, Any, List

from pathlib import Path # a konvertalashoz

'''
Útmutató a fájl függvényeinek a használatához

Új felhasználó hozzáadása:

new_user = {
    "id": 4,  # Egyedi felhasználó azonosító
    "name": "Szilvás Szabolcs",
    "email": "szabolcs@plumworld.com"
}

Felhasználó hozzáadása a JSON fájlhoz:

add_user(new_user)

Hozzáadunk egy új kosarat egy meglévő felhasználóhoz:

new_basket = {
    "id": 104,  # Egyedi kosár azonosító
    "user_id": 2,  # Az a felhasználó, akihez a kosár tartozik
    "items": []  # Kezdetben üres kosár
}

add_basket(new_basket)

Új termék hozzáadása egy felhasználó kosarához:

user_id = 2
new_item = {
    "item_id": 205,
    "name": "Szilva",
    "brand": "Stanley",
    "price": 7.99,
    "quantity": 3
}

Termék hozzáadása a kosárhoz:

add_item_to_basket(user_id, new_item)

Hogyan használd a fájlt?

Importáld a függvényeket a filehandler.py modulból:

from filehandler import (
    add_user,
    add_basket,
    add_item_to_basket,
)

 - Hiba esetén ValuErrort kell dobni, lehetőség szerint ezt a 
   kliens oldalon is jelezni kell.

'''

# A JSON fájl elérési útja

# JSON_FILE_PATH = ""
USERS_FILE_PATH = Path("data/users.json")
DATA_FILE_PATH = Path("data/data.json")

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

def save_json(path: str, data: Dict[str, Any]) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

# users.jsonhoz adja
def add_user(user: Dict[str, Any]) -> None:
    users_data = load_json(USERS_FILE_PATH)
    users = users_data.get("Users", [])
    # data.json-bol atmentjuk ha van meg user
    data = load_json(DATA_FILE_PATH)
    data_users = data.get("Users", [])
    exists_id = {u["id"] for u in users}
    for u in data_users:
        if u["id"] not in exists_id:
            users.append(u)
            exists_id.add(u["id"])
    # ha volt meg user a data.json-ben torolhetjuk (ott mar nem kell, a users.json kezeli)
    if "Users" in data:
        del data["Users"]
    # duplikacio ellenorzese
    for u in users:
        if u["id"] == user["id"]:
            raise ValueError("Mar letezik ilyen felhasznalo!")
        if u["email"] == user["email"]:
            raise ValueError("Mar letezik ilyen felhasznalo!")
    users.append(user)
    users_data["Users"] = users
    save_json(USERS_FILE_PATH, users_data)
    save_json(DATA_FILE_PATH, data)

# data.jsonhoz adja
def add_basket(basket: Dict[str, Any]) -> None:
    # letezik-e a felhasznalo akihez kosarat adunk
    users_data = load_json(USERS_FILE_PATH)
    users = users_data.get("Users", [])
    user_exists = any(u["id"] == basket["user_id"] for u in users)
    if not user_exists:
        raise ValueError("Nincs ilyen felhasznalo!")
    data = load_json(DATA_FILE_PATH)
    baskets = data.get("Baskets", [])
    # duplikacio ellenorzes
    for b in baskets:
        if b["id"] == basket["id"]:
            raise ValueError("Mar letezik ilyen kosar!")
    baskets.append(basket)
    data["Baskets"] = baskets
    save_json(DATA_FILE_PATH, data)

def add_item_to_basket(user_id: int, item: Dict[str, Any]) -> None:
    data = load_json(DATA_FILE_PATH)
    baskets = data.get("Baskets", [])
    # a felhasznalohoz tartozo kosar
    basket = None
    for b in baskets:
        if b["user_id"] == user_id:
            basket = b
            break
    if not basket:
        raise ValueError("Nincs kosar ezzel a user id-val!")
    # duplikacio ellenorzes
    for i in basket["items"]:
        if i["item_id"] == item["item_id"]:
            raise ValueError("Mar letezik ilyen id a kosarban!")
    basket["items"].append(item)
    data["Baskets"] = baskets
    save_json(DATA_FILE_PATH, data)
