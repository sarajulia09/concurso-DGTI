
import sqlite3

class AlumnosDAO:
    def __init__(self):
        self.db_name = "concurso_dgeti.db"


    def insertar(self, alumno_objeto):
        """Recibe un objeto de la clase Alumno y lo guarda en la BD"""
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            try:
                cursor.execute("""
                INSERT INTO alumnos (matricula, nombre, nss, plantel, calificacion, idDiciplina)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                alumno_objeto.matricula,
                alumno_objeto.nombre,
                alumno_objeto.nss,
                alumno_objeto.plantel,
                alumno_objeto.calificacion,
                alumno_objeto.diciplina.idDiciplina # Guardamos solo el ID de la diciplina, no el objeto completo
            ))
            conexion.commit()
            except sqlite3.IntegrityError:
                # Si la matricula ya existe, lanzamos un error de logica de negocio
                raise ValueError("La matrícula ya se encuentra registrada en el sistema.") 
                def modificar(self, alumno_objeto):
        """Recibe un objeto de la clase Alumno y guarda en su matricula el nuevo valor, si es que se desea modificar, de lo contrario se mantiene el mismo valor"""
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute("""
                UPDATE alumnos
                SET nombre = ?, nss = ?, plantel = ?, calificacion = ?, idDiciplina = ?
                WHERE matricula = ?
            """, (
                alumno_objeto.nombre,
                alumno_objeto.nss,
                alumno_objeto.plantel,
                alumno_objeto.calificacion,
                alumno_objeto.diciplina.idDiciplina,
                alumno_objeto.matricula # Condicion clave para saber a quien modificar
            ))
            conexion.commit() 

            def eliminar(self, matricula):
                """Elimina un alumno usansdo su matricula como identificador unico"""
                with sqlite3.connect(self.db_name) as conexion:
                    cursor = conexion.cursor()
                    cursor.execute("DELETE FROM alumnos WHERE matricula = ?", (matricula,))
                    conexion.commit()