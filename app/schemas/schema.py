from pydantic import BaseModel, EmailStr, field_validator
from typing import List

from pydantic import Field

'''

Útmutató a fájl használatához:

Az osztályokat a schema alapján ki kell dolgozni.

A schema.py az adatok küldésére és fogadására készített osztályokat tartalmazza.
Az osztályokban az adatok legyenek validálva.
 - az int adatok nem lehetnek negatívak.
 - az email mező csak e-mail formátumot fogadhat el.
 - Hiba esetén ValuErrort kell dobni, lehetőség szerint ezt a 
   kliens oldalon is jelezni kell.

'''

ShopName='Webshop'

class User(BaseModel):
    id: int
    name: str
    email: EmailStr

    @field_validator("id")
    def id_poz_egesz(cls, id):
        if id < 0:
            raise ValueError("Az id csak pozitiv egesz szam lehet!")
        return id

class Item(BaseModel):
    item_id: int
    name: str
    brand: str
    price: float
    quantity: int

    @field_validator("item_id", "quantity")
    def poz(cls, v):
        if v < 0:
            raise ValueError("Csak pozitiv szam lehet!")
        return v
    
    @field_validator("price")
    def poz_ar(cls, ar):
        if ar < 0:
            raise ValueError("Az ar csak pozitiv lehet!")
        return ar

class Basket(BaseModel):
    id: int
    user_id: int
    items: List[Item] = Field(default_factory=list)
    # mert ha = [] lenne, nem biztonsagos, mindenhez ugyanazt az ures listat rendelne
    # igy mindig uj ures lista

    @field_validator("id", "user_id")
    def poz_ids(cls, v):
        if v < 0:
            raise ValueError("Csak pozitiv szam lehet!")
        return v