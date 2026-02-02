from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView


class EmailValidatorApp(App):
    def build(self):
        # Устанавливаем заголовок окна
        self.title = "Проверка Email: Денеко + Синякин"

        # Основной контейнер
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        # Заголовок
        title_label = Label(
            text="Проверка Email",
            font_size='24sp',
            size_hint_y=None,
            height=50,
            bold=True
        )
        main_layout.add_widget(title_label)

        # Поле для ввода email
        self.email_input = TextInput(
            hint_text="Введите email (например: user@example.ru)",
            multiline=False,
            size_hint_y=None,
            height=40,
            font_size='16sp'
        )
        main_layout.add_widget(self.email_input)

        # Кнопка проверки
        self.check_button = Button(
            text="Проверить",
            size_hint_y=None,
            height=50,
            font_size='18sp',
            background_color=(0.2, 0.6, 0.8, 1)
        )
        self.check_button.bind(on_press=self.validate_email)
        main_layout.add_widget(self.check_button)

        # Прокручиваемая область для результатов
        scroll_view = ScrollView(size_hint=(1, 1))

        self.result_label = Label(
            text="Результат проверки будет отображён здесь...",
            font_size='16sp',
            size_hint_y=None,
            text_size=(400, None),
            valign='top',
            halign='left',
            color=(0.2, 0.2, 0.2, 1)
        )
        self.result_label.bind(texture_size=self._update_label_height)

        scroll_view.add_widget(self.result_label)
        main_layout.add_widget(scroll_view)

        return main_layout

    def _update_label_height(self, instance, value):
        instance.height = instance.texture_size[1]

    def validate_email(self, instance):
        """Базовая валидация email"""
        email = self.email_input.text.strip()

        if not email:
            self.result_label.text = "Ошибка: Поле email не может быть пустым"
            return

        # Проверка наличия @
        if '@' not in email:
            self.result_label.text = "Ошибка: Email должен содержать символ @"
            return

        # Проверка количества @
        if email.count('@') > 1:
            self.result_label.text = "Ошибка: Email должен содержать только один символ @"
            return

        # Разделение на локальную часть и домен
        parts = email.split('@')
        if len(parts) != 2:
            self.result_label.text = "Ошибка: Неверный формат email"
            return

        local_part, domain = parts

        # Проверка длины локальной части
        if len(local_part) < 1:
            self.result_label.text = "Ошибка: Локальная часть email слишком короткая"
            return

        # Проверка длины домена
        if len(domain) < 3:
            self.result_label.text = "Ошибка: Домен слишком короткий"
            return

        # Проверка наличия точки в домене
        if '.' not in domain:
            self.result_label.text = "Ошибка: Домен должен содержать точку"
            return

        # Проверка, что домен не заканчивается точкой
        if domain.endswith('.'):
            self.result_label.text = "Ошибка: Домен не может заканчиваться точкой"
            return

        # Проверка, что точка после @
        if '@' in email and '.' in email:
            at_position = email.find('@')
            dot_position = email.find('.', at_position)
            if dot_position == -1:
                self.result_label.text = "Ошибка: Точка должна быть после символа @"
                return

        # Если все проверки пройдены
        self.result_label.text = f"✅ Email '{email}' прошел базовую проверку\n\n"
        self.result_label.text += f"Локальная часть: {local_part}\n"
        self.result_label.text += f"Домен: {domain}"


if __name__ == '__main__':
    EmailValidatorApp().run()

    #dfssd