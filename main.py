import flet as ft
from settings import *
import login_ui

def main(page: ft.Page):
    page.title = APP_NAME
    page.window.max_height = MAX_HEIGHT
    page.window.max_width = MAX_WIDTH

    login = login_ui.Login_ui(page=page)


    primeira_vez = True #Mude para testar
    if primeira_vez == True:
        login.TelaMain()
    else:
        page.appbar =  ft.AppBar(
            title=APP_NAME,
            actions=[
                ft.IconButton(ft.Icons.MENU)
            ]
        )
        page.bottom_appbar = ft.NavigationBar(
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icons.CALENDAR_MONTH),
                ft.NavigationBarDestination(icon=ft.Icons.ADS_CLICK),
                ft.NavigationBarDestination(icon=ft.Icons.TRENDING_UP)
            ]
        )

if __name__ == '__main__':
    ft.run(main)