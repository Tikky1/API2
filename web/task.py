from fastapi import FastAPI
from fastapi import Body, Header
from fastapi import HTTPException
from models import TaskCreate,Task,TaskOut
from models import User, UserCreate, UserOut
from service import task as service_task
from service import auth
from exceptions import Missing, Duplicate
from fastapi import Depends, APIRouter
from data.base import SessionLocal
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer


def get_db():
    with SessionLocal() as session:
        yield session 

bearer=OAuth2PasswordBearer(tokenUrl="/token/")


router = APIRouter(prefix="/tasks", tags=["tasks"])
register_router=APIRouter(prefix="/register", tags=["register"])
token_router=APIRouter(prefix="/token",tags=["token"])
ping_router=APIRouter(prefix="/ping",tags=["ping"])


def common_params(q: str | None = None, limit:int=10, offset:int=0, 
db=Depends(get_db)) -> dict:
    params = {"q":q, "limit":limit, "offset":offset}
    return params
    
    
@token_router.get("/")
def get_current_user(token:str=Depends(bearer),db=Depends(get_db)):
    return service_task.kullanıcı_getir(token, db)
    
    
    
@router.get("/", response_model=list[TaskOut])
def list_tasks(
        user=Depends(get_current_user),
        done: bool | None = None,
        params:dict=Depends(common_params),#Depends amacı fonk çağrıldığına ilk Depends içindeki çalışır işi biter ana fonk çalışır 
        db=Depends(get_db)
):
    return service_task.listele(db,user)
    




@router.get("/{task_id}",response_model=TaskOut)
def get_task(task_id: int, db=Depends(get_db),user=Depends(get_current_user)):
    return service_task.task_getir(task_id,db,user)



@router.post("/", status_code=201, response_model=TaskOut)
def create_task(
        gorev: TaskCreate = Body(),
        db=Depends(get_db),
        user=Depends(get_current_user)
):
    return service_task.task_üret(db,gorev,user)



@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, db=Depends(get_db),user=Depends(get_current_user)):
    return service_task.task_sil(task_id,db,user)



@router.patch("/{task_id}")
def patch(task_id: int, done: bool=Body(embed=True), db=Depends(get_db)):
    return service_task.düzelt(task_id,done, db)
    
    

@register_router.post("/", response_model=UserOut)
def register(
            user:UserCreate=Body(),
            db=Depends(get_db)
):
    
    return service_task.kullanıcı_oluştur(user,db)
    
@register_router.get("/", response_model=list[UserOut])
def get_all_users(db=Depends(get_db)):
    
    return service_task.kullanıcı_listele(db)



    
    
@register_router.get("/")
def verify(
    password1:str,
    password2:str
):
    return service_task.doğrula(password1,password2)
    
    
    
@token_router.post("/")
def token(
    form_data: OAuth2PasswordRequestForm=Depends(),#fastapi form_data içine verileri otomatik dolduruyor
    db=Depends(get_db) 
):
    user_name=form_data.username
    password=form_data.password
    
    token=service_task.jeton(user_name,password,db)
    return token 
    
    



        
@token_router.get("/me")
def get_me(user=Depends(get_current_user)):
    return user
    
    
    
@ping_router.get("/")
def ping():
    return {"message":"pong"}