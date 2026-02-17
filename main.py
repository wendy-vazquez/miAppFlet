import flet as ft

def main(page: ft.Page):
    page.title = "Mi App Flet"
    page.add(ft.Text("Hola desde mi app flet!"))

ft.app(target=main)

