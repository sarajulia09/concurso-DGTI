
from pydoc import pager

import flet as ft
from views.panelAdministrador_view import PanelAdministradorView
from models.database import crear_tablas

def main(page: ft.Page):
    page.title = "App Concurso DGETI"
    page.window_width = 800
    page.window_height = 600
    # Tema institucional de DGETI (guinda principal tomado del sitio de referencia)
    page.theme = ft.Theme.appbar_theme.LIGHT
    page.theme = ft.Theme(color_scheme_seed="#611232")  
    page.bgcolor = "#F7F4EF"



def route_change(e):
    ruta = pager.route
    print(f"--- DISPARANDO RUTEADOR: {ruta} ---")

    # Limpiamos las vistas en el stack para una SPA optica
    pager.views.clear()

    # 1 ruta principal que carga el panel que creeaste
    if ruta == "/":
        pager.views.append(
        