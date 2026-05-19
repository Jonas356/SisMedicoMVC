from flask import Blueprint, request, redirect, url_for, flash
from models.paciente_model import Paciente
import views.paciente_view as paciente_view

paciente_bp = Blueprint('paciente_bp', __name__)

@paciente_bp.route('/')
def index():
    pacientes = Paciente.get_all() 
    return paciente_view.list(pacientes)

@paciente_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        edad = request.form.get('edad')
        direccion = request.form.get('direccion')
        telefono = request.form.get('telefono')
        
        nuevo = Paciente(nombre, int(edad), direccion, telefono)
        nuevo.save() #
        return redirect(url_for('paciente_bp.index'))
    return paciente_view.create()

@paciente_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    paciente = Paciente.get_by_id(id) 
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        edad = request.form.get('edad')
        direccion = request.form.get('direccion')
        telefono = request.form.get('telefono')
        
        paciente.update(nombre, int(edad), direccion, telefono) 
        return redirect(url_for('paciente_bp.index'))
    return paciente_view.edit(paciente)

@paciente_bp.route('/delete/<int:id>')
def delete(id):
    paciente = Paciente.get_by_id(id)
    if paciente:
        paciente.delete() 
    return redirect(url_for('paciente_bp.index'))

@paciente_bp.route('/<int:id>/historial')
def historial(id):
    paciente = Paciente.get_by_id(id)
    return paciente_view.historial(paciente, paciente.consultas)