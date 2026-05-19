from flask import Flask, redirect, url_for
from database import db
from controllers.medico_controller import medico_bp
from controllers.paciente_controller import paciente_bp
from controllers.consulta_controller import consulta_bp

app = Flask(__name__)
app.config['SECRET_KEY'] = 'clave_entorno_clinico_742'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clinica.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

app.register_blueprint(medico_bp, url_prefix='/medicos')
app.register_blueprint(paciente_bp, url_prefix='/pacientes')
app.register_blueprint(consulta_bp, url_prefix='/consultas')

@app.route('/')
def home():
    return redirect(url_for('consulta_bp.index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all() 
    app.run(debug=True)