from db import main_db
import flet as ft


def main(page: ft.Page):
    page.title = 'Список покупок'
    page.theme_mode = ft.ThemeMode.LIGHT

    items_list = ft.Column(spacing=6)

    filter_dropdown = ft.Dropdown(value="all", width=220)

    filter_dropdown.options = [
        ft.dropdown.Option('все'),
        ft.dropdown.Option('купленные'),
        ft.dropdown.Option('некупленные'),
    ]

    def currant_filter():
        return filter_dropdown.value or 'all'
    
    def redraw_list():
        items_list.controls.clear()
        items = main_db.get_items(filter_mode=currant_filter())
        for item_id, name, bought in items:
            items_list.controls.append(view_item(item_id=item_id, name=name, bought=bought))
        page.update()

    def view_item(item_id: int, name: str, bought: int):
        cb = ft.Checkbox(value=(bought == 1))

        name_text = ft.Text(name, expand=True)

        def on_toogle(e):
            main_db.set_bought(item_id=item_id, bought=1 if cb.value else 0)
            redraw_list()

        cb.on_change = on_toogle

        def on_delete(_):
            main_db.delete_item(item_id=item_id)
            redraw_list()

        delete_btn = ft.IconButton(icon=ft.Icons.DELETE, tooltip='Удалить', on_click=on_delete)

        return ft.Row([cb, name_text, delete_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    
    def add_item_ui(_):
        text = (text_input.value or "").strip()
        if not text:
            text_input.error_text = 'Введите товар'
            page.update()
            return
        
        text_input.error_text = None
        main_db.add_item(name=text, bought=0)

        text_input.value = ""
        redraw_list()

    def on_filter_change(_):
        redraw_list()

    filter_dropdown.on_change = on_filter_change

    text_input = ft.TextField(label='Новый товар', expand=True, on_submit=add_item_ui)
    add_button = ft.ElevatedButton("ADD", on_click=add_item_ui)

    page.add(
        ft.Row([text_input, add_button]),
        ft.Row([ft.Text('Показать:'), filter_dropdown]),
        ft.Divider(),
        items_list,
    )

    redraw_list()

if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)