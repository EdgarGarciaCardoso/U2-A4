from flask_sqlalchemy import SQLALchemy
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/juegos'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLALchemy(app)

from flask import Flask, render_template, request, redirect, url_for
from config import db
from models import Juego
import controllers
db.init_app(app)


with app.app_context():
    db.create_all()


@app.route('/')
def index():
    """Página principal: muestra todos los juegos."""
    juegos = controllers.listar_juegos()
    return render_template('index.html', juegos=juegos)


@app.route('/juego/<int:id>')
def detalle_juego(id):
    """Muestra la información detallada de un juego."""
    juego = controllers.obtener_juego_por_id(id)
    if not juego:
        return render_template('404.html'), 404
    return render_template('detalle.html', juego=juego)


@app.route('/nuevo', methods=['GET', 'POST'])
def nuevo_juego():
    """Formulario para agregar un nuevo juego."""
    if request.method == 'POST':
        nombre = request.form['nombre']
        genero = request.form['genero']
        plataforma = request.form['plataforma']
        anio = request.form['anio']

        controllers.insertar_juego(nombre, genero, plataforma, anio)
        return redirect(url_for('index'))

    return render_template('nuevo.html')


@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar_juego(id):
    """Formulario para editar un juego existente."""
    juego = controllers.obtener_juego_por_id(id)
    if not juego:
        return render_template('404.html'), 404

    if request.method == 'POST':
        nombre = request.form['nombre']
        genero = request.form['genero']
        plataforma = request.form['plataforma']
        anio = request.form['anio']

        controllers.actualizar_juego(id, nombre, genero, plataforma, anio)
        return redirect(url_for('detalle_juego', id=id))

    return render_template('editar.html', juego=juego)


@app.route('/eliminar/<int:id>', methods=['POST'])
def eliminar_juego(id):
    """Elimina un juego y redirige a la lista principal."""
    controllers.eliminar_juego(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
