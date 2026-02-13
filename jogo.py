import flet as ft

def main(page: ft.Page):
    # Variável com a imagem certa
    imagem_correta = "Dorama"
    
    # Texto para feedback
    mensagem = ft.Text(
        f"Qual é a {imagem_correta}",
        text_align=ft.TextAlign.CENTER,
        size=20,
        height=50
    )

    # Função Jogue
    def jogue(e):
        imagem_selecionada = e.control.content.value
        if imagem_selecionada == imagem_correta:
            e.control.bgcolor = ft.Colors.PINK_300
            e.control.image.opacity = 0.3
            e.control.content.value = "😁"
            e.control.content.size = 40
            mensagem.value = "Parabéns! Você é INCRÍVEL"
        else:
            e.control.bgcolor = ft.Colors.RED_200
            e.control.image.opacity = 0.3
            e.control.content.value = "🤔"
            e.control.content.size = 40
            mensagem.value = f"Ops! Você ERROU feio! {imagem_correta}. Tente de novo."
        
        container_anime.on_click = None
        container_dorama.on_click = None

        btn_jogue_novamente.visible = True

        page.update()
    
    # Função Jogue Novamente
    def jogue_novamente(e):
        btn_jogue_novamente.visible = False
        mensagem.value = f"Clique na {imagem_correta}"

        container_anime.image.opacity = 1.0
        container_anime.on_click = jogue
        container_anime.content.size = 0
        container_anime.content.value = "Anime"

        container_dorama.image.opacity = 1.0
        container_dorama.on_click = jogue
        container_dorama.content.size = 0
        container_dorama.content.value = "Dorama"
        
        page.update()

    # Container anime
    container_anime = ft.Container(
        content=ft.Text(
            "Anime",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/dark_moon.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogue_novamente
    )

    # Container Dorama
    container_dorama = ft.Container(
        content=ft.Text(
            "Dorama",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/download.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogue_novamente
    )

    # Container Série
    container_serie = ft.Container(
        content=ft.Text(
            "Série",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/serie.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogue_novamente
    )

    # Botão "Jogar Novamente"
    btn_jogue_novamente = ft.Button(
        "Jogue Novamente",
        visible=False,
        on_click=jogue_novamente
    )

    page.add(
        ft.Column(
            [
                ft.Text(
                    "Selecione o anime/dorama correto",
                    size=50,
                    weight="bold",
                    color= "#ba0b0b"
                ),
                mensagem,
                ft.Row(
                    [
                        container_anime,
                        container_dorama
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                btn_jogue_novamente
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=25
        )
    )

ft.run(main)