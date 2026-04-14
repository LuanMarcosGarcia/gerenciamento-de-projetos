import flet as ft
import requests
import json
from datetime import datetime

# Config da API
API_BASE_URL = "http://127.0.0.1:8000"


def main(page: ft.Page):
    page.title = "Gerenciamento de Projetos"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 30
    page.window.width = 1100
    page.window.height = 750
    page.scroll = ft.ScrollMode.AUTO

    # Centralização da página
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Definição de Cores (Verde e Preto)
    PRIMARY_GREEN = "#00FF41"
    BG_BLACK = "#0D0D0D"
    CARD_BG = "#1A1A1A"

    # Variaveis Globais
    access_token = None
    current_user = None

    # Tela de Login
    def show_login():
        page.clean()
        page.bgcolor = BG_BLACK

        login_email = ft.TextField(
            label="Email",
            width=380,
            keyboard_type=ft.KeyboardType.EMAIL,
            border_color=PRIMARY_GREEN,
            focused_border_color=PRIMARY_GREEN,
            label_style=ft.TextStyle(color=PRIMARY_GREEN),
            cursor_color=PRIMARY_GREEN
        )

        login_password = ft.TextField(
            label="Senha",
            password=True,
            width=380,
            can_reveal_password=True,
            border_color=PRIMARY_GREEN,
            focused_border_color=PRIMARY_GREEN,
            label_style=ft.TextStyle(color=PRIMARY_GREEN),
            cursor_color=PRIMARY_GREEN
        )

        def fazer_login(e):
            nonlocal access_token, current_user

            if not login_email.value or not login_password.value:
                page.overlay.append(ft.SnackBar(
                    ft.Text("Preencha todos os campos!",
                            color=ft.Colors.BLACK),
                    bgcolor=ft.Colors.AMBER,
                    open=True
                ))
                page.update()
                return

            try:
                response = requests.post(
                    f"{API_BASE_URL}/auth/login",
                    data={
                        "email": login_email.value,
                        "password": login_password.value
                    }
                )

                if response.status_code == 200:
                    data = response.json()
                    access_token = data["access_token"]

                    page.overlay.append(ft.SnackBar(
                        ft.Text("Login bem-sucedido!", color=ft.Colors.BLACK),
                        bgcolor=PRIMARY_GREEN,
                        open=True
                    ))
                    page.update()
                    show_dashboard()
                else:
                    page.overlay.append(ft.SnackBar(
                        ft.Text("Login falhou! Verifique suas credenciais.",
                                color=ft.Colors.WHITE),
                        bgcolor=ft.Colors.RED_ACCENT_700,
                        open=True
                    ))
                    page.update()

            except Exception as ex:
                page.overlay.append(ft.SnackBar(
                    ft.Text(
                        f"Erro de conexão: {str(ex)}", color=ft.Colors.WHITE),
                    bgcolor=ft.Colors.RED_700,
                    open=True
                ))
                page.update()

        login_btn = ft.ElevatedButton(
            "LOGIN",
            on_click=fazer_login,
            width=380,
            height=50,
            style=ft.ButtonStyle(
                color=ft.Colors.BLACK,
                bgcolor=PRIMARY_GREEN,
                shape=ft.RoundedRectangleBorder(radius=8),
            )
        )

        # Container Centralizado (Sem ícones)
        login_card = ft.Container(
            content=ft.Column(
                [
                    ft.Text("GERENCIADOR DE PROJETOS", size=24,
                            weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN),
                    ft.Text("Acesse sua conta",
                            size=14, color=ft.Colors.GREY_500),
                    ft.Divider(color=PRIMARY_GREEN, height=20, thickness=0.5),
                    login_email,
                    login_password,
                    ft.Container(height=10),
                    login_btn,
                    ft.TextButton(
                        content=ft.Text(
                            "Não tem conta? Cadastre-se", color=PRIMARY_GREEN),
                        on_click=lambda e: show_register()
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=15
            ),
            padding=40,
            width=450,
            border_radius=20,
            bgcolor=CARD_BG,
            border=ft.border.all(1, PRIMARY_GREEN),
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color=ft.Colors.with_opacity(0.2, PRIMARY_GREEN),
            )
        )

        page.add(login_card)
        page.update()

    # Tela de Cadastro
    def show_register():
        page.clean()
        page.add(
            ft.Column([
                ft.Text("Cadastro - Em desenvolvimento",
                        size=24, color=PRIMARY_GREEN),
                ft.ElevatedButton(
                    "Voltar",
                    on_click=lambda e: show_login(),
                    style=ft.ButtonStyle(
                        bgcolor=PRIMARY_GREEN, color=ft.Colors.BLACK)
                )
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        )
        page.update()

    def show_dashboard():
        page.clean()
        page.add(
            ft.Column([
                ft.Text("Bem vindo Ademir!", size=28,
                        weight=ft.FontWeight.BOLD, color=PRIMARY_GREEN),
                ft.Text(f"Hoje: {datetime.now().strftime('%d/%m/%Y')}",
                        size=16, color=ft.Colors.GREY_400),
                ft.Divider(color=PRIMARY_GREEN),
                ft.Text("Dashboard - Em desenvolvimento",
                        size=20, color=ft.Colors.GREY_600)
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        )
        page.update()

    # Iniciar com a tela de login
    show_login()


if __name__ == "__main__":
    ft.run(main)
