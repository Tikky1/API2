from models import TaskDB, Task, Users, User
import exceptions
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from service import auth
from jose import jwt, JWTError
from config import settings
from datetime import datetime, UTC, timedelta


    


def get_all(db,user):
    
    session=db
    
    return session.execute(select(TaskDB). where(TaskDB.owner_id==user.user_id)).scalars().all()



def create_task(title:str, done:bool, priority:int,db,user):
    
    session=db

    try:
        task=TaskDB(title=title, done=done, priority=priority,owner_id=user.user_id)
        session.add(task)
        session.commit()
        session.refresh(task)
        return task
    except IntegrityError: 
        session.rollback()
        raise exceptions.Duplicate("Aynı isimde 2 task olamaz")
        
        
        
def delete_task(task,db,user):
    
    session=db
    
    session.delete(task)
    session.commit()
        
        
def get_one(task_id,db):
    session=db
    task=session.execute(select(TaskDB).where(TaskDB.id==task_id)).scalar_one_or_none()
    return task

        
def update(task_id: int, done: bool,db):
    
    session=db

    task=session.get(TaskDB, task_id)
    if not task==None:
        task.done=done
        session.commit()
        return Task.model_validate(task)
    else:
        raise exceptions.Missing("Bu id de bir task yok")
        
        
def create_user(user_name:str, password:str,db):
    
    session=db
    hashed=auth.hash_password(password)
    user=Users(user_name=user_name,password=hashed)
    session.add(user)
    session.commit()
    session.refresh(user)
    return User.model_validate(user)
    
    
    
def get_all_users(db):
    session=db
    users=session.execute(select(Users)).scalars().all()
    return users

def get_user_by_user_name(user_name:str, db):
    session=db
    return session.execute(select(Users).where(Users.user_name==user_name)).scalar_one_or_none()
    
def verify(
    password1:str,
    password2:str
):
    hashed=auth.hash_password(password1)
    
    test1=auth.verify_password(password1,hashed)
    test2=auth.verify_password(password2,hashed)
    test3=auth.verify_password(hashed,hashed)
    
    return test1,test2,test3
    
    
    
def token(
    user_name:str,
    password:str,
    db
):
    session=db
    sorgu=select(Users).where(Users.user_name==user_name)
    user=session.scalars(sorgu).first()
    if user==None:
        raise exceptions.Wrong_Entry("İsim veya şifre hatalı")
    if not auth.verify_password(password,user.password):
        raise exceptions.Wrong_Entry("İsim veya şifre hatalı")
    else:
        token_dict={"sub":user_name, "exp":datetime.now(UTC)+timedelta(minutes=30)}
        return jwt.encode(token_dict,settings.secret_key,settings.algorithm)
        
        
def get_current_user(token:str, db):
    try:
        sonuc=jwt.decode(token,settings.secret_key,algorithms=[settings.algorithm])
        user_name=sonuc.get("sub")
        
        if user_name is None:
            raise exceptions.Wrong_Entry("isim veya şifre hatalı")
            
    except JWTError:
        raise exceptions.Wrong_Entry("isim veya şifre hatalı")
        
    user=get_user_by_user_name(user_name,db)
    if user is None:
        raise exceptions.Wrong_Entry("isim veya şifre hatalı")
    return user
    