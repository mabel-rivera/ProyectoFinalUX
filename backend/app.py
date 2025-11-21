
    
"""Aplicación Flask con autenticación JWT y base de datos SQLite.

Endpoints expuestos bajo el prefijo /api (por ejemplo: /api/login, /api/perfil).
Se habilita CORS solo para el host de desarrollo de Angular (http://localhost:4200).
"""

import os
from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate

from backend.routes.auth import auth_bp
from backend.routes.users import users_bp
from backend.models import db

def create_app():
    app = Flask(__name__)
    
    # Configuración
    app.config["JWT_SECRET_KEY"] = "clave_secreta_super_segura"  # Cambiar en producción
    # Usar path absoluto para la base de datos
    # Use an 'instance' directory (keeps DB out of source tree) and build absolute path
    instance_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'instance'))
    os.makedirs(instance_dir, exist_ok=True)
    db_path = os.path.join(instance_dir, 'afri-play.db')
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    print(f"Base de datos en: {db_path}")
    
    # Inicializar extensiones
    CORS(app, resources={r"/api/*": {"origins": ["http://localhost:4200"]}})  # Solo permitir el frontend de Angular en desarrollo
    JWTManager(app)
    db.init_app(app)
    migrate = Migrate(app, db)
    
    # Crear la base de datos si no existe (usar la misma ruta absoluta)
    with app.app_context():
        if not os.path.exists(db_path):
            db.create_all()
    
    # Registrar blueprints
    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(users_bp, url_prefix="/api")
    
    @app.route('/')
    def home():
        return jsonify({"mensaje": "API Flask"})
    
    return app


if __name__ == '__main__':
    app = create_app()
    # Ejecutar en 0.0.0.0 para que sea accesible desde otras máquinas en la LAN si hace falta
    app.run(debug=True, host='0.0.0.0', port=5000)