from app import db

class Juego(db.Model):
    _tablename_='juego'
    id = db.Columns(dbString(255), nullable=false)
    description = db.Columns(db.String(255), nullable=false)
    precio = db.Column(db.Numeric(9,2), nullable=False)
