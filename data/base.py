from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import TaskDB
from config import settings


con:str=settings.database_url

eng=create_engine(con)#veritabanı ile uygulama arasındaki bağlantı köprüsü. Veritabanına gönderilen tüm komutlar burdan geçer

SessionLocal=sessionmaker(eng)#veritabanı işlemleri yapabilmek için geçici alanlar oluşturur(oturum,session)