import flet as ft
from datetime import datetime
import random

FILE_NAME = "history.txt"

NAMES = ["Алексей", "Мария", "Иван", "Ольга", "Дастан", "Улан", "Азим", "Айбала"]


def main_page(page: ft.Page):
    page.title = 'Мое первое приложение'
    page.theme_mode = ft.ThemeMode.LIGHT

    text_hello = ft.Text(value='Hello Geeks')

    greeting_history = []

    history_text = ft.Text(value='История приветствий:\n')
    history_visible = True

    def load_history():
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                lines = f.readlines()
                for line in lines:
                    greeting_history.append(line.strip())
        except:
            pass
        update_history_text()

    def save_to_file(message):
        with open(FILE_NAME, "a", encoding="utf-8") as f:
            f.write(message + "\n")

    def update_history_text():
        history_text.value = "История приветствий:\n" + '\n'.join(greeting_history)

    def on_button_click(_):
        name = name_input.value
        current_time = datetime.now().strftime("%Y:%m:%d - %H:%M:%S")

        if name:
            text_hello.color = None

            message = f"{current_time} - Привет, {name}!"
            text_hello.value = message
            name_input.value = ""

            greeting_history.append(message)

            if len(greeting_history) > 5:
                greeting_history[:] = greeting_history[-5:]

            save_to_file(message)
            update_history_text()
        else:
            text_hello.color = ft.Colors.RED
            text_hello.value = 'Введите имя'

        page.update()

    def clear_history(_):
        greeting_history.clear()
        open(FILE_NAME, "w").close()
        history_text.value = 'История приветствий:\n'
        page.update()

    def toggle_theme(_):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
        page.update()

    
    def random_name(_):
        name_input.value = random.choice(NAMES)
        page.update()

    def toggle_history(_):
        nonlocal history_visible
        history_visible = not history_visible

        history_text.visible = history_visible
        clear_button.visible = history_visible

        if history_visible:
            toggle_history_button.text = "Скрыть историю"
        else:
            toggle_history_button.text = "Показать историю"

        page.update()

    name_input = ft.TextField(
        on_submit=on_button_click,
        label='Введите имя',
        expand=True
    )

    send_button = ft.ElevatedButton(
        'send',
        icon=ft.Icons.SEND,
        on_click=on_button_click
    )

    random_button = ft.ElevatedButton(
        'Случайное имя',
        on_click=random_name
    )

    theme_button = ft.IconButton(
        icon=ft.Icons.BRIGHTNESS_6,
        on_click=toggle_theme
    )

    clear_button = ft.ElevatedButton(
        'Очистить историю',
        on_click=clear_history
    )

    toggle_history_button = ft.ElevatedButton(
        'Скрыть историю',
        on_click=toggle_history
    )

    main_row = ft.Row([name_input, send_button, random_button, theme_button])
    history_row = ft.Row([history_text])
    control_row = ft.Row([clear_button, toggle_history_button])

    page.add(text_hello, main_row, history_row, control_row)

    load_history()


ft.app(main_page)