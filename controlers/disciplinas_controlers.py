# controllers/diciplinas_controller.py
"""Controller for disciplinas (disciplinas) operations."""
import importlib
import os
import sys

base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if base_dir not in sys.path:
    sys.path.insert(0, base_dir)

# Intentamos importar el módulo con varias convenciones de nombre (mayúsculas/minúsculas)
try:
    from models.diciplinas import Diciplinas, DiciplinasDAO # pyright: ignore[reportMissingImports]
except Exception:
    try:
        from models.Diciplinas import Diciplinas, DiciplinasDAO # pyright: ignore[reportMissingImports]
    except Exception:
        # Ultimo recurso: cargar dinámicamente intentando ambas variantes
        mod = None
        for modname in ("models.diciplinas", "models.Diciplinas"):
            try:
                mod = importlib.import_module(modname)
                break
            except Exception:
                mod = None

        if mod is None:
            raise

        Diciplinas = getattr(mod, "Diciplinas")
        DiciplinasDAO = getattr(mod, "DiciplinasDAO")


class DiciplinasController:
    def __init__(self, vista):
        # Guardamos la referencia a la vista para poder enviarle respuestas (mensajes de exito o error)
        self.vista = vista
        # Creamos una instancia de la clase DiciplinasDAO para poder interactuar con la base de datos
        self.diciplinas_dao = DiciplinasDAO()

    # Funcion para agregar una nueva diciplina, recibe el nombre de la diciplina a agregar
    def agregar_diciplina(self, nombre):
        """Logica de negocio y control para dar de alta una nueva diciplina"""
        # Validacion simple de logica de negocio: ¡que el nombre no este vacio o lleno de espacios!
        if not nombre or nombre.strip() == "":
            self.vista.mostrar_mensaje("El nombre de la diciplina no puede estar vacio.", es_error=True)
            return

        try:
            # Si todo esta bien; llamamos al modelo para insertar
            self.diciplinas_dao.insertar(nombre.strip())
            self.vista.mostrar_mensaje(f"¡Diciplina {nombre} agregada correctamente!")
            self.vista.limpiar_formulario_diciplina()  # Le pedimos a la vista que limpie su caja de texto
        except Exception as e:
            self.vista.mostrar_mensaje(f"Error al guardar en la base de datos: {e}", es_error=True)

    # funcion para modificar una diciplina, recibe el id de la diciplina a modificar y el nuevo nombre
    def modificar_diciplina(self, id_diciplina, nuevo_nombre):
        """Logica de negocio y control para modificar una diciplina existente"""
        if not nuevo_nombre or nuevo_nombre.strip() == "":
            self.vista.mostrar_mensaje("El nombre de la diciplina no puede estar vacio.", es_error=True)
            return

        try:
            self.diciplinas_dao.modificar(id_diciplina, nuevo_nombre.strip())
            self.vista.mostrar_mensaje("¡Diciplina modificada correctamente!")
            self.vista.limpiar_formulario_diciplina()  # Le pedimos a la vista que limpie su caja de texto
        except Exception as e:
            self.vista.mostrar_mensaje(f"Error al modificar en la base de datos: {e}", es_error=True)

    # Funcion para eliminar una diciplina, recibe el id de la diciplina a eliminar
    def eliminar_diciplina(self, id_diciplina):
        """Logica para eliminar una diciplina por su ID"""
        try:
            # Aqui va nuestra regla de negocio: mandamos a borrar el DAO
            self.diciplinas_dao.eliminar(id_diciplina)
            self.vista.mostrar_mensaje("¡Diciplina eliminada correctamente!")
            self.vista.actualizar_lista_diciplinas()
        except Exception as e:
            self.vista.mostrar_mensaje(f"Error al eliminar en la base de datos: {e}", es_error=True)