import sqlite3

class DiciplinasDAO:
    def __init__(self):
        self.db_name = "concurso_dgeti.db"

    def insertar(self, nombre_diciplina):
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute("INSERT INTO diciplinas (nombre) VALUES (?)", (nombre_diciplina,))
            conexion.commit()
    
    def eliminar(self, id_diciplina):
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM diciplinas WHERE idDiciplina = ?", (id_diciplina,))
            conexion.commit()
            
    def modificar(self, id_diciplina, nuevo_nombre):
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            # Usamos el ID para saber exacatamente que fila modificar
            cursor.execute("""
                UPDATE diciplinas
                SET nombre = ?
                WHERE idDiciplina = ?
            """, (nuevo_nombre, id_diciplina))
            conexion.commit()

        def listar(self):
            with sqlite3.connect(self.db_name) as conexion:
                cursor = conexion.cursor()
                cursor.execute("SELECT idDiciplina, nombre FROM diciplinas")
                return cursor.fetchall()