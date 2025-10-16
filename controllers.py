from models import Juego
from config import db


def insertar_juego(nombre, genero, plataforma, anio):
    nuevo_juego = Juego(
        nombre=nombre,
        genero=genero,
        plataforma=plataforma,
        anio=anio
    )
    db.session.add(nuevo_juego)
    db.session.commit()
    return nuevo_juego



def listar_juegos():
    return Juego.query.all()


def obtener_juego_por_id(id):
    return Juego.query.get(id)



def actualizar_juego(id, nombre=None, genero=None, plataforma=None, anio=None):
    juego = Juego.query.get(id)
    if not juego:
        return None

    if nombre:
        juego.nombre = nombre
    if genero:
        juego.genero = genero
    if plataforma:
        juego.plataforma = plataforma
    if anio:
        juego.anio = anio

    db.session.commit()
    return juego

def eliminar_juego(id):
    juego = Juego.query.get(id)
    if not juego:
        return None

    db.session.delete(juego)
    db.session.commit()
    return True
