#
#  Import LIBRARIES
import flet as ft

#  Import FILES
#  ______________________
#


@ft.component
def app() -> ft.Container:
    count, set_count = ft.use_state(0)  # type: ignore
    count: int = count

    return ft.Container(
        content=ft.Row(
            controls=[
                ft.Text(value=f"{count}"),
                ft.Button(content="Add", on_click=lambda: set_count(count + 1)),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        expand=True,  # Tells container to take all available space
        alignment=ft.Alignment.CENTER,  # Centers the Row inside that space
    )


ft.run(main=lambda page: page.render(component=app))  # type: ignore
