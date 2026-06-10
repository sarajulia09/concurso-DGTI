import flet as ft
from controlers.disciplinas_controlers import DiciplinasController

class DiciplinasView(ft.Column):
    def __init__(self, page):
        self.page_ref = page
        super().__init__(expand=True, spacing=15)

        self.controller = DiciplinasController(self)

        self.lista_diciplinas = ft.ListView(
            expand=True,
            spacing=8,
            padding=10
        )

        self.controls = [
            ft.Row(
                controls=[
                    ft.IconButton(
                        icon=ft.icons.ARROW_BACK,
                        on_click=lambda _: self.page_ref.go("/"),
                        tooltip="Volver al panel"
                    ),
                    ft.Text("Gestion de Diciplinas", size=26, weight=ft.FontWeight.BOLD),
                    ft.Container(expand=True),
                    ft.IconButton(
                        icon=ft.icons.ADD,
                        tooltip="Agregar diciplina",
                        on_click=self.abrir_dialogo_agregar
                    ),
                ],
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            ft.Divider(),
            ft.Text("Diciplinas registradas", size=16, weight=ft.FontWeight.W_500),
            self.lista_diciplinas,
        ]

        self.actualizar_lista_diciplinas()

    def build(self):
        return self
    
    #--- Dialogos y acciones de usuario ---
    def abrir_dialogo_agregar(self, e):
        text_nombre = ft.TextField(
            label="Nombre de la nueva diciplina",
            autofocus=True,
            on_submit=lambda _: guardar(None),
        )

        def guardar(_):
            self.controller.register_diciplina(text_nombre.value)
            self._cerrar_dialogo(dialogo)

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text("Agregar nueva diciplina"),
            content=text_nombre,
            actions=[
                ft.TextButton("Cancelar", on_click=lambda _: self._cerrar_dialogo(dialogo)),
                ft.ElevatedButton("Guardar", icon=ft.icons.SAVE, on_click=guardar),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self._abrir_dialogo(dialogo)

    def abrir_dialogo_editar(self, id_diciplina, nombre_actual):
        txt_nuevo_nombre = ft.TextField(
            label="Nuevo nombre",
            value=nombre_actual,
            autofocus=True,
            on_submit=lambda _: guardar(None),
        )

        def guardar(_):
            self.controller.modificar_diciplina(id_diciplina, txt_nuevo_nombre.value)
            self._cerrar_dialogo(dialogo)

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text("Editar diciplina"),
            content=txt_nuevo_nombre,
            actions=[
                ft.TextButton("Cancelar", on_click=lambda _: self._cerrar_dialogo(dialogo)),
                ft.ElevatedButton("Actualizar", icon=ft.icons.SAVE, on_click=guardar),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self._abrir_dialogo(dialogo)

    def confirmar_eliminar(self, id_disciplina, nombre):
        def eliminar(_):
            self.controller.eliminar_disciplina(id_disciplina, nombre)
            self._cerrar_dialogo(dialogo)

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text("Eliminar disciplina"),
            content=ft.Text(f"¿seguro que deseas eliminar '{nombre}'?"),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda _: self._cerrar_dialogo(dialogo)),
                ft.ElevatedButton("Eliminar", icon=ft.icons.DELETE, on_click=eliminar),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self._abrir_dialogo(dialogo)

    def mostrar_mensaje(self, mensaje, es_error=False):
        self.page_ref.snack_bar.open = True
        self.page_ref.update()

    def limpiar_formulario_disciplinas(self):
        self.actualizar_lista_diciplinas()

    def actualizar_lista_disciplina(self):
        disciplinas = self.controller.dao.listar_todas()

        if not disciplinas:
            self.lista_disciplinas.controls = [
                ft.Container(
                    content=ft.Text("No hay disciplinas registradas."),
                    padding=10,
                )
            ]
            self.page_ref.update()
            return
        
        self.lista.disciplinas.controls = []
        return
