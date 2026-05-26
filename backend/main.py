from fastapi import FastAPI,Depends,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from model import Account
from database import sessionlocal,engine
import database_models


database_models.Base.metadata.create_all(bind = engine)

app = FastAPI()


# CORS for React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()


Accounts=[
     Account(id=1,account_holder="Dinesh",account_type="saving account",balance=1999.00),
     Account(id=2,account_holder="Phani",account_type="salary account",balance=4999.00),
     Account(id=3,account_holder="John",account_type="fixed deposite acoount",balance=999.00),
     Account(id=4,account_holder="naru",account_type="joint account",balance=99.00),
]


def init_db():
    db = sessionlocal()

    existing_count = db.query(database_models.Account).count()

    if existing_count == 0:
        for detail in Accounts :
            db.add(database_models.Account(**detail.model_dump()))
        db.commit()
        print("Database initialized with sample accounts.")
        
    db.close()

init_db() 

@app.get("/")
def greet():
    return {
        "Welcome to FastAPI"
    }


#Get all Accounts

@app.get("/accounts/")
def get_all_accounts(db: Session = Depends(get_db)):
    acts = db.query(database_models.Account).all()
    return acts

#Get -Rerieve account by ID

@app.get("/accounts/{account_id}")
def get_account_by_id(account_id : int,db : Session = Depends(get_db)):
         account = db.query(database_models.Account).filter(database_models.Account.id == account_id).first()
     
         if account:
             return account
         return {'error':'account not found'}
         


#Post -Create New Account

@app.post("/accounts/")
def create_account(account: Account,db: Session =Depends(get_db)):
    db.add(database_models.Account(**account.model_dump()))
    db.commit()
    return{
        "message":"Account created successfully",
        "account":account
        }



#put-update account

@app.put("/accounts/{account_id}")
def update_account(account_id:int,account:Account,db: Session = Depends(get_db)):
     db_account = db.query(database_models.Account).filter(database_models.Account.id == account_id).first()

     if not db_account:
        raise HTTPException(status_code=404, detail="Account not found")
     db_account.account_holder= account.account_holder
     db_account.account_type = account.account_type
     db_account.balance=account.balance
     db.commit()
     db.refresh(db_account)
     return{
                "message":"Account updated successfully",
                "account":db_account

            }
    

#Delete - Remove a account

@app.delete("/accounts/{account_id}")
def delete_account(account_id:int,db: Session = Depends(get_db)):
    db_account=db.query(database_models.Account).filter(database_models.Account.id == account_id).first()
    if not db_account:
        raise HTTPException(status_code=404, detail="details not found")
    db.delete(db_account)
    db.commit()

    return{
                "message":"Account deleted successfully"
            }
    
        
        