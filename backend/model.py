from pydantic import BaseModel

class Account(BaseModel):
    # id:int
    account_holder:str
    account_type:str
    balance:float

    