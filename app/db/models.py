from app.db.database import Base
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, unique=True)
    password = Column(String)
    nombre = Column(String)
    apellido = Column(String)
    correo = Column(String, unique=True)
    direccion = Column(String, nullable=True)
    creacion_user = Column(DateTime, default=datetime.now, onupdate=datetime.now)


# #Modelo de usuario completo
# class User(BaseModel):
#     id: int
#     nombre: str
#     apellido: str
#     direccion: Optional[str]
#     creacion_user: datetime=datetime.now