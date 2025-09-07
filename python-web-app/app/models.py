from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class ExperimentalData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    variable_name = db.Column(db.String(100), nullable=False)
    value = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, nullable=False)

    def __repr__(self):
        return f'<ExperimentalData {self.variable_name}: {self.value} at {self.timestamp}>'