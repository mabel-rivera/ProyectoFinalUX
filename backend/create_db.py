import sqlite3
import os

# Crear el directorio instance si no existe
os.makedirs('instance', exist_ok=True)

# Crear la base de datos
conn = sqlite3.connect('instance/afri-play.db')
c = conn.cursor()

# Crear la tabla de usuarios
c.execute('''
CREATE TABLE IF NOT EXISTS user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
''')

conn.commit()
conn.close()

print("Base de datos creada en instance/afri-play.db")