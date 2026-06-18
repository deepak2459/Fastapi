from pydantic import BaseModel


class Postcreate(BaseModel):
    name:str
    tittle:str
