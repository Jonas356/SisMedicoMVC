from database import db

class Consulta(db.Model):
    __tablename__ = 'consultas'
    id_consulta = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.Date, nullable=False)
    diagnostico = db.Column(db.Text, nullable=False)
    tratamiento = db.Column(db.Text, nullable=False)
    
    id_medico = db.Column(db.Integer, db.ForeignKey('medicos.id_medico'), nullable=False)
    id_paciente = db.Column(db.Integer, db.ForeignKey('pacientes.id_paciente'), nullable=False)

    def __init__(self, fecha, id_medico, id_paciente, diagnostico, tratamiento):
        self.fecha = fecha
        self.id_medico = id_medico
        self.id_paciente = id_paciente
        self.diagnostico = diagnostico
        self.tratamiento = tratamiento

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Consulta.query.all()

    @staticmethod
    def get_by_id(id):
        return Consulta.query.get(id)

    def update(self, fecha=None, id_medico=None, id_paciente=None, diagnostico=None, tratamiento=None):
        if fecha and id_medico and id_paciente and diagnostico and tratamiento:
            self.fecha = fecha
            self.id_medico = id_medico
            self.id_paciente = id_paciente
            self.diagnostico = diagnostico
            self.tratamiento = tratamiento
            db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()