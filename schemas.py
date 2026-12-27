import secrets
from pydantic import BaseModel

class reg_format(BaseModel):
    email:str
    password:str
    username:str

session_id= secrets.token_urlsafe(32)