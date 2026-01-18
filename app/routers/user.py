from fastapi import APIRouter, Depends
from app.schemas import User, UserData, UpdateUser
from app.db.database import get_db
from sqlalchemy.orm import Session
from app.db import models

usuarios=[]

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/")
def ver_usuarios(db:Session = Depends(get_db)):
    data = db.query(models.User).all()
    return data

@router.get("/{user_id}")
def ver_usuario(user_id:int, db:Session = Depends(get_db)):
    usuario = db.query(models.User).filter(models.User.id == user_id).first()
    if not usuario:
        return f"No se encontro un usuario con id {user_id}"
    return usuario

@router.post("/crear_usuario")
def crear_usuario(user: User, db:Session = Depends(get_db)):
    usuario=user.model_dump()
    nuevo_usuario = models.User(
        username = usuario["username"],
        password = usuario["password"],
        nombre = usuario["nombre"],
        apellido = usuario["apellido"],
        correo = usuario["correo"],
        direccion = usuario["direccion"]
    )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)

    return "Usuario creado satisfactoriamente"

@router.put("/modificar_usuario/{user_id}")
def modificar_usuario(user_id:int, userData:UserData, db:Session = Depends(get_db)):
    usuario = db.query(models.User).filter(models.User.id == user_id).first()

    if not usuario:
        return f"No se encontro un usuario con id {user_id}"   
    
    try:
        usuario.nombre = userData.nombre
        usuario.apellido = userData.apellido
        usuario.direccion = userData.direccion
        usuario.creacion_user = userData.creacion_user

        db.commit()
        db.refresh(usuario)
        
        return f"Usuario nº{user_id} actualizado"
    except Exception as e:
        return {"error": str(e)}
    
@router.patch("/actualizar_usuario/{user_id}")
def actualizar_usuario(user_id:int, userData:UpdateUser, db:Session = Depends(get_db)):
    usuario = db.query(models.User).filter(models.User.id == user_id).first()

    if not usuario:
        return f"No se encontro un usuario con id {user_id}"   
    
    db.query(models.User).filter(models.User.id == user_id).update(userData.model_dump(exclude_unset=True), synchronize_session=False)
    db.commit()
    return f"Usuario nº{user_id} actualizado"

    

@router.delete("/borrar_usuario/{user_id}")
def borrar_usuario(user_id:int, db:Session = Depends(get_db)):
    usuario = db.query(models.User).filter(models.User.id == user_id).first()

    if not usuario:
        return f"No se encontro un usuario con id {user_id}"

    db.delete(usuario)
    db.commit()
    return f"Usuario nº{user_id} borrado correctamente"
