#this is made to prevent import loop
#contains stuffs db and main both uses

import secrets

from dns.rdtypes import txtbase
from pydantic import BaseModel

class reg_format(BaseModel):
    email:str
    password:str
    username:str

session_id= secrets.token_urlsafe(32)