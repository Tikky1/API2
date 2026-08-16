from fastapi import Body, Header
import data.task
from models import Task, TaskCreate,User,UserCreate
import exceptions



def task_getir(task_id: int,db,user):
    task=data.task.get_one(task_id,db)
    if task is None or task.owner_id!=user.user_id:
        raise exceptions.Missing("Bu id de bir task yok")

    return Task.model_validate(task)
    
   
    
def listele(
    db,
    user:User,
    done: bool | None = None,
    q: str | None = None,
    limit: int = 10,
    offset: int = 0,
):
    tasks=data.task.get_all(db,user)

    
    sonuc = []
    sonuc2 = []
    list = []
    low = []
    list.extend(tasks[offset:offset + limit])

    if done is not None:

        for task in list:

            if task.done == done:
                sonuc.append(task)

    if done is None:
        return list

    if not sonuc == []:
        if q is not None:
            L = q.lower()
            for task in sonuc:
                low = task.title.lower()
                if L in low:
                    sonuc2.append(task)
            if sonuc2 == []:
                return sonuc
            else:
                return sonuc2
        if q is None:
            return sonuc

    return sonuc





def task_üret(
    db,
    gorev: TaskCreate,
    user:User
):
    return Task.model_validate(data.task.create_task(gorev.title, gorev.done, gorev.priority,db,user))
    
    
    
    
    # or task.owner_id!=user.user_id:
    
    
def task_sil(task_id:int,db,user):
    task=data.task.get_one(task_id,db)
    
    if task is None :
        raise exceptions.Missing("Bu id de bir task yok")
        
    return data.task.delete_task(task,db,user)
            
            
            
def düzelt(task_id: int, done: bool,db):          
    return data.task.update(task_id, done,db)
    
    
def kullanıcı_oluştur(
    user:UserCreate,
    db
):
    return data.task.create_user(user.user_name,user.password,db)
    
    
def kullanıcı_listele(db):
    return data.task.get_all_users(db)
    
    
def doğrula(
    password1:str,
    password2:str
):
    return data.task.verify(password1,password2)
    
    
    
def jeton(
    user_name:str,
    password:str,
    db
):
    token=data.task.token(user_name,password,db)
    return {"access_token":token,"token_type":"bearer"}
    
    
def kullanıcı_getir(token:str, db):
    return data.task.get_current_user(token,db)