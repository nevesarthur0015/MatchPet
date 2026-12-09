from .extensions import database, login_manager
from flask_login import UserMixin


@login_manager.user_loader
def load_usuario(id_usuario):
    return Usuario.query.get(int(id_usuario))

#O "UserMixin" torna possível o "current_user"
class Usuario(database.Model, UserMixin):
    id= database.Column(database.Integer, primary_key=True)
    username= database.Column(database.String, nullable=False)
    senha= database.Column(database.String, nullable=False)
    email= database.Column(database.String, unique=True, nullable=False)
