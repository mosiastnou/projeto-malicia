import flet as ft
from settings import *

class Login_ui:
    def __init__(self, page):
        self.page = page
    
#Tela de login_____________________________________________________________________________________________
        self.login = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(APP_NAME, weight='bold', size=30, margin=ft.Margin.only(top=30, bottom=30)),
                    ft.Text('Login:', size=20),
                    ft.TextField(hint_text='Nome de Usuário'),
                    ft.TextField(hint_text='Senha', margin=ft.Margin.only(bottom=20)),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_AROUND,
                        controls=[
                            ft.Button(content='Cadastrar'),
                            ft.Button(content='Login')
                        ]
                    )
                ]
            )
        )
    def TelaMain(self):
        self.page.add(self.login)