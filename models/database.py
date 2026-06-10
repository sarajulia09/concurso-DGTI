

import sqlite3

def create_tablas():
    conexion = sqlite3.connect("concurso_dgeti.db")
    cursor = conexion.cursor()
  
    # Tabla de diciplinas (El ID se genera solo)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS diciplinas (
            idDiciplina INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL
            )
    """)

    # Tabla de alumnos
    cursor.execute("""
    CREATE TABLA IF NOT EXISTS alumnos (
    idAlumno INTEGER PRIMARY KEY AUTOINCREMENT,
    matricula TEXT NOT NULL,
    nombre TEXT NOT NULL,
    nss TEXT NOT NULL,
    plantel TEXT NOT NULL,
    calificacion REAL NOT NULL,
    idDiciplina INTEGER NOT NULL,
    FOREIGN KEY (idDiciplina) REFERENCES diciplinas(idDiciplina)
    )
    """)

    conexion.commit()
    conexion.close()    