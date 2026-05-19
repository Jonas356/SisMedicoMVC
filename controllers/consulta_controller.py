from flask import Blueprint, request, redirect, url_for, flash, Response
from models.consulta_model import Consulta
from models.medico_model import Medico
from models.paciente_model import Paciente
from datetime import datetime
import views.consulta_view as consulta_view
import csv
import io

consulta_bp = Blueprint('consulta_bp', __name__)

@consulta_bp.route('/')
def index():
    fecha_filtro = request.args.get('fecha_filtro')
    if fecha_filtro:
        try:
            fecha_f = datetime.strptime(fecha_filtro, '%Y-%m-%d').date()
            consultas = Consulta.query.filter_by(fecha=fecha_f).all()
        except ValueError:
            consultas = Consulta.get_all()
    else:
        consultas = Consulta.get_all()
    return consulta_view.list(consultas, fecha_filtro)

@consulta_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        fecha_str = request.form.get('fecha')
        id_medico = int(request.form.get('id_medico'))
        id_paciente = int(request.form.get('id_paciente'))
        diagnostico = request.form.get('diagnostico')
        tratamiento = request.form.get('tratamiento')
        
        if not fecha_str or not id_medico or not id_paciente or not diagnostico:
            flash('Complete todos los campos obligatorios.', 'danger')
            return redirect(url_for('consulta_bp.create'))
            
        fecha = datetime.strptime(fecha_str, '%Y-%m-%d').date()
        
        nueva = Consulta(fecha, id_medico, id_paciente, diagnostico, tratamiento)
        nueva.save()
        
        return redirect(url_for('consulta_bp.index'))
        
    return consulta_view.create(Medico.get_all(), Paciente.get_all())

@consulta_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    consulta = Consulta.get_by_id(id) 
    if not consulta:
        return "Consulta no encontrada", 404
        
    if request.method == 'POST':
        fecha = datetime.strptime(request.form.get('fecha'), '%Y-%m-%d').date()
        id_medico = int(request.form.get('id_medico'))
        id_paciente = int(request.form.get('id_paciente'))
        diagnostico = request.form.get('diagnostico')
        tratamiento = request.form.get('tratamiento')
        
        consulta.update(fecha, id_medico, id_paciente, diagnostico, tratamiento)
        return redirect(url_for('consulta_bp.index'))
        
    return consulta_view.edit(consulta, Medico.get_all(), Paciente.get_all())

@consulta_bp.route('/delete/<int:id>')
def delete(id):
    consulta = Consulta.get_by_id(id)
    if consulta:
        consulta.delete() 
    return redirect(url_for('consulta_bp.index'))

@consulta_bp.route('/exportar')
def exportar_reporte():
    consultas = Consulta.get_all() 
    output = io.StringIO()
    writer = csv.writer(output, delimiter=';')
    writer.writerow(['ID Consulta', 'Fecha', 'Paciente', 'Edad', 'Medico', 'Especialidad', 'Diagnostico', 'Tratamiento'])
    
    for c in consultas:
        writer.writerow([
            c.id_consulta, c.fecha.strftime('%d/%m/%Y'),
            c.paciente.nombre, c.paciente.edad,
            c.medico.nombre, c.medico.especialidad,
            c.diagnostico, c.tratamiento
        ])
    output.seek(0)
    return Response(output.getvalue(), mimetype="text/csv", headers={"Content-disposition": "attachment; filename=reporte_consultas.csv"})