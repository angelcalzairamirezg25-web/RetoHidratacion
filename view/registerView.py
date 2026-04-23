import flet as ft

class RegisterView:
    def __init__(self, page: ft.Page):
        self.page = page

    def build(self):
        titulo = ft.Text(
            value="Crear Cuenta", 
            size=30, 
            color=ft.Colors.BLUE_900, 
            weight=ft.FontWeight.BOLD
        )
        
        subtitulo = ft.Text(
            value="¡Únete al reto de la hidratación!",
            size=16,
            color=ft.Colors.BLUE_GREY_700
        )

        input_nombre = ft.TextField(
            label="Nombre Completo",
            prefix_icon=ft.Icons.PERSON_OUTLINE,
            border_color=ft.Colors.BLUE_400
        )

        input_correo = ft.TextField(
            label="Correo Electrónico",
            prefix_icon=ft.Icons.EMAIL_OUTLINED,
            border_color=ft.Colors.BLUE_400
        )

        input_edad = ft.TextField(
            label="Edad",
            prefix_icon=ft.Icons.CAKE_OUTLINED,
            border_color=ft.Colors.BLUE_400,
            width=150
        )

        boton_registrar = ft.ElevatedButton(
            "Finalizar Registro",
            bgcolor=ft.Colors.CYAN_700,
            color=ft.Colors.WHITE,
            width=250,
            on_click=lambda _: print("Registro exitoso")
        )

        boton_regresar = ft.TextButton(
            "¿Ya tienes cuenta? Inicia sesión",
            on_click=lambda _: self.page.go("/login")
        )

        registro_container = ft.Column(
            controls=[
                titulo, subtitulo, ft.Container(height=10),
                input_nombre, input_correo, input_edad,
                ft.Container(height=20), boton_registrar, boton_regresar
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15
        )

        return registro_container