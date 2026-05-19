from flask import Blueprint, request, redirect, url_for, flash
from models.medico_model import Medico
import views.medico_view as medico_view

medico_bp = Blueprint('medico_bp', __name__)

@medico_bp.route('/')
def index():
    medicos = Medico.get_all() 
    return medico_view.list(medicos)

@medico_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        especialidad = request.form.get('especialidad')
        telefono = request.form.get('telefono')
        correo = request.form.get('correo')
        
        if not nombre or not especialidad:
            flash('Nombre y Especialidad son requeridos', 'danger')
            return redirect(url_for('medico_bp.create'))
            
        nuevo = Medico(nombre, especialidad, telefono, correo)
        nuevo.save()
        return redirect(url_for('medico_bp.index'))
    return medico_view.create()

@medico_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    medico = Medico.get_by_id(id) 
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        especialidad = request.form.get('especialidad')
        telefono = request.form.get('telefono')
        correo = request.form.get('correo')
        
        medico.update(nombre, especialidad, telefono, correo)
        return redirect(url_for('medico_bp.index'))
    return medico_view.edit(medico)

@medico_bp.route('/delete/<int:id>')
def delete(id):
    medico = Medico.get_by_id(id)
    if medico:
        medico.delete() 
    return redirect(url_for('medico_bp.index'))