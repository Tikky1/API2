from pydantic import BaseModel, Field, field_validator
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import func
import datetime

class Task(BaseModel):
    
    model_config = {"from_attributes": True}#pydantic normalde dict okur ama bu sayede sqlAlchemy modellerini de okuyabilir

    
    id:int
    title:str = Field(min_length=3, max_length=200)
    done:bool=False
    priority:int = Field(default=3, ge=1, le=5)
    internal_note:str = ""
    
    
    @field_validator("title")#bu değişkenin olduğu yeri kontrol edicen demek
    @classmethod#bu kontrolü nesne daha oluşmadan kontrol edilmesine yarar
    def strip_title(cls, title: str) -> str:#cls class kısaltması ve nesne oluşmadan kontrol edilceği için direkt class referans alır
        temiz=title.strip()
        if temiz == "":
            raise ValueError("Başlık sadece boşluktan oluşmaz")
        return temiz

class TaskCreate(BaseModel):
    title:str
    done:bool
    priority:int
    
class TaskOut(BaseModel):
    id:int
    title:str
    done:bool
    priority:int
    
    
class User(BaseModel):
    model_config = {"from_attributes": True}
    
    user_id:int
    user_name:str
    password:str
    created_at:datetime.datetime
    
    @field_validator("user_name")
    @classmethod
    def strip_name(cls,user_name:str) ->str:
        temiz=user_name.strip()
        if temiz=="":
            raise ValueError("isim boş olamaz")
        return temiz
    
    
class UserCreate(BaseModel):
    user_name:str
    password:str
    
class UserOut(BaseModel):
    user_name:str
    created_at:datetime.datetime
    
    
class sqlAlchemy(DeclarativeBase):
    pass
    
class TaskDB(sqlAlchemy):
    __tablename__="gorev2"
    
    id:Mapped[int]=mapped_column(primary_key=True)#Mapped bu alanın bir kolona eşlendiğini belirtir
    title:Mapped[str]=mapped_column(unique=True)
    done:Mapped[bool]=mapped_column()
    priority:Mapped[int]=mapped_column()
    due_date:Mapped[datetime.datetime|None]=mapped_column()
    owner_id:Mapped[int]=mapped_column()
    
    
class Users(sqlAlchemy):
    __tablename__="users"
    
    user_id:Mapped[int]=mapped_column(primary_key=True)
    user_name:Mapped[str]=mapped_column(unique=True)
    password:Mapped[str]=mapped_column()
    created_at:Mapped[datetime.datetime|None]=mapped_column(server_default=func.now(),default=datetime.datetime.now)
    
