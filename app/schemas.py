from pydantic import BaseModel
from typing import Optional
from datetime import datetime

#Modelo de usuario completo
class User(BaseModel):
    username: str
    password: str
    nombre: str
    apellido: str
    correo: str
    direccion: Optional[str]
    creacion_user: datetime=datetime.now

#Modelo de usuario para patch
class UpdateUser(BaseModel):
    password: str = None
    nombre: str = None
    apellido: str = None
    direccion: Optional[str] = None
    creacion_user: datetime= None

#Modelo de usuario para modificación
class UserData(BaseModel):
    nombre: str
    apellido: str
    direccion: Optional[str]
    creacion_user: datetime=datetime.now