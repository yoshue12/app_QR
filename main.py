import flet as ft
import pyperclip
from convert import Create_QR

def main(page: ft.Page):
    qr_bytes = {"data":None}
    page.bgcolor = ft.Colors.INDIGO_500
    page.vertical_alignment = "center"
    page.horizontal_alignment = "center"

    qr_container = ft.Container(
        content=ft.Icon(ft.Icons.QR_CODE_2, size=100, color=ft.Colors.WHITE54),
        width=400,
        height=450,
        bgcolor = ft.Colors.INDIGO_600,
        border_radius = 20,
        padding=30
    )

    url_input = ft.TextField(
        width = 280,
        height = 50,
        hint_text= "Ejm. 'https://url.com/' ",
        hint_style= ft.TextStyle(color=ft.Colors.BLACK),
        label = "Pega tu URL aquí",
        label_style = ft.TextStyle(color=ft.Colors.INDIGO_300),
        border = ft.InputBorder.NONE,
        color = ft.Colors.BLACK,
        prefix_icon = ft.Icon(ft.Icons.ADD_LINK , color =  ft.Colors.BLACK)
    )

    def generar_QR(e):
        url = url_input.value

        if not url:
            return

        img = Create_QR(url)

        if img:
            qr_bytes["data"] = img
            qr_container.content = ft.Image(
                src=f"data:image/png;base64,{img}",
                width = 50,
                height = 50,
                fit = "contain"
            )
            url_input.value = ""
            page.update()
    
    def copy_QR(e):
        if qr_bytes["data"]:
            pyperclip.copy(f"data:image/png;base64,{qr_bytes['data']}")

    button = ft.ElevatedButton(
        content = "Generar QR",
        width = 480,
        height = 50,
        bgcolor = ft.Colors.INDIGO,
        icon= ft.Icon(ft.Icons.QR_CODE),
        on_click = generar_QR
    )

    button_copy = ft.ElevatedButton(
        width = 50,
        height = 50,
        bgcolor = ft.Colors.INDIGO,
        icon= ft.Icon(ft.Icons.CONTENT_COPY_ROUNDED),
        on_click= copy_QR
    )

    button_download = ft.ElevatedButton(
        width = 50,
        height = 50,
        bgcolor = ft.Colors.INDIGO,
        icon= ft.Icon(ft.Icons.DOWNLOAD)
    )

    left_panel = ft.Column([
        ft.Text(
            "Genera tu código QR",
            width = 400,
            size = 24,
            text_align= "center",
            weight = "w800"
        ),
        ft.Container(
            url_input,
            width = 480,
            height = 50,
            border_radius= 20,
            bgcolor = ft.Colors.WHITE
        ),
        button,
        ft.Row([
            button_copy,
            button_download
        ],
        alignment = ft.MainAxisAlignment.CENTER,
        spacing = 20
        )
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing =20,
        expand = True,
    )

    container_text = ft.Container(
        ft. Row([
            ft.Container(
                left_panel,
                padding=ft.padding.symmetric(horizontal=40)
            ),
            qr_container
        ]
        ),
        border_radius = 20,
        width = 1000,
        height = 500,
        bgcolor = ft.Colors.INDIGO_400
    )

    page.add(container_text)


ft.run(main)