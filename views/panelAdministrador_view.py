import flet as ft

class PanelAdministradorView(ft.Column):
    def __init__(self, page):
        self.page_ref = page
        super().__init__(
            controls=[
                ft.Text("Panel de Administrador", size=30, weight=ft.FontWeight.BOLD),
                ft.Text("Bienvenido al panel de administración. Aquí puedes gestionar las disciplinas y los alumnos del concurso DGETI.", size=16),
                ft.ElevayedButton("Gestionar Alumnos",
                                  icon=ft.Icons.PEOPLE,
                                  on_click=lambda e: self._page_ref.go("/gestonar_alumnos")),
                ft.ElevayedButton("Gestionar Disciplinas",
                                    icon=ft.Icons.SCHOOl,
                                    on_click=lambda e: self._page_ref.go("/gestionar_diciplinas"))
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )