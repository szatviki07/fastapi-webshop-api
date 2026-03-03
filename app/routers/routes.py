from schemas.schema import User, Basket, Item
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi import FastAPI, HTTPException, Request, Response, Cookie, Header
from fastapi import APIRouter
from typing import List

from data.filereader import (
    get_user_by_id,
    get_basket_by_user_id,
    get_all_users,
    get_total_price_of_basket
)

from data.filehandler import (
    add_user,
    add_basket,
    add_item_to_basket,
    load_json,
    save_json
)

'''

Útmutató a fájl használatához:

- Minden route esetén adjuk meg a response_modell értékét (típus)
- Ügyeljünk a típusok megadására
- A függvények visszatérési értéke JSONResponse() legyen
- Minden függvény tartalmazzon hibakezelést, hiba esetén dobjon egy HTTPException-t
- Az adatokat a data.json fájlba kell menteni.
- A HTTP válaszok minden esetben tartalmazzák a 
  megfelelő Státus Code-ot, pl 404 - Not found, vagy 200 - OK

'''

USERS_FILE_PATH = "data/users.json"
DATA_FILE_PATH = "data/data.json"

# tokenhez segedfuggveny
def read_token() -> str:
    with open("data/token.txt", "r", encoding="utf-8") as file:
        return file.read().strip()


routers = APIRouter()


@routers.post('/adduser', response_model=User)
def adduser(user: User, token: str = Header(None)) -> JSONResponse:
    helyes_token = read_token()
    if token != helyes_token:
        raise HTTPException(status_code=403, detail="Ervenytelen token!")
    try:
        add_user(user.model_dump())
        return JSONResponse(status_code=201, content=user.model_dump())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@routers.post('/addshoppingbag', response_model=str)
def addshoppingbag(userid: int, token: str = Header(None)) -> JSONResponse:
    helyes_token = read_token()
    if token != helyes_token:
        raise HTTPException(status_code=403, detail="Ervenytelen token!")
    try:
        basket = Basket(id=userid + 100, user_id=userid, items=[])
        add_basket(basket.model_dump())
        return JSONResponse(status_code=201, content="Sikeres kosar hozzarendeles.")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@routers.post('/additem', response_model=Basket)
def additem(userid: int, item: Item) -> JSONResponse:
    try:
        add_item_to_basket(userid, item.model_dump())
        basket_items = get_basket_by_user_id(userid)
        basket = Basket(id=userid + 100, user_id=userid, items=basket_items)
        return JSONResponse(status_code=200, content=basket.model_dump())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@routers.put('/updateitem', response_model=Basket)
def updateitem(userid: int, itemid: int, updateItem: Item) -> JSONResponse:
    try:
        data = load_json(DATA_FILE_PATH)
        baskets = data.get("Baskets", [])
        basket = None
        for b in baskets:
            if b["user_id"] == userid:
                basket = b
                break
        # basket = next((b for b in baskets if b["user_id"] == userid), None)
        if not basket:
            raise HTTPException(status_code=404, detail="A felhasznalonak nincs kosara!")
        found = False
        for item in basket["items"]:
            if item["item_id"] == itemid:
                item.update(updateItem.model_dump())
                found = True
                break
        if not found:
            raise HTTPException(status_code=404, detail="Nincs a megadott termek a kosarban")
        save_json(DATA_FILE_PATH, data)
        return JSONResponse(status_code=200, content=basket)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@routers.delete('/deleteitem', response_model=Basket)
def deleteitem(userid: int, itemid: int) -> JSONResponse:
    try:
        data = load_json(DATA_FILE_PATH)
        baskets = data.get("Baskets", [])
        basket = None
        for b in baskets:
            if b["user_id"] == userid:
                basket = b
                break
        if not basket:
            raise HTTPException(status_code=404, detail="A felhasznalonak nincs kosara!")
        count_before = len(basket["items"])
        basket["items"] = [item for item in basket["items"] if item["item_id"] != itemid]
        if len(basket["items"]) == count_before:
            raise HTTPException(status_code=404, detail="A termek nem tallahato!")
        save_json(DATA_FILE_PATH, data)
        return JSONResponse(status_code=200, content=basket)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    

@routers.get('/user', response_model=User)
def user(userid: int) -> JSONResponse:
    try:
        user_data = get_user_by_id(userid)
        return JSONResponse(status_code=200, content=user_data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@routers.get('/users', response_model=List[User])
def users() -> JSONResponse:
    try:
        all_users = get_all_users()
        return JSONResponse(status_code=200, content=all_users)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@routers.get('/shoppingbag', response_model=List[Item])
def shoppingbag(userid: int) -> JSONResponse:
    try:
        basket_items = get_basket_by_user_id(userid)
        return JSONResponse(status_code=200, content=basket_items)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@routers.get('/getusertotal', response_model=float)
def getusertotal(userid: int) -> JSONResponse:
    try:
        total = get_total_price_of_basket(userid)
        return JSONResponse(status_code=200, content=total)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))



