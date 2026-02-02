from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

# Настройка цвета окна
Window.clearcolor = (0.95, 0.95, 0.98, 1)


class EmailValidatorApp(App):
    def build(self):
        # Устанавливаем заголовок окна
        self.title = "Проверка Email: Денеко + Синякин"

        # Основной контейнер
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        # Заголовок
        title_label = Label(
            text="Проверка Email с определением доменной зоны",
            font_size='24sp',
            size_hint_y=None,
            height=50,
            bold=True,
            color=(0.2, 0.4, 0.7, 1)
        )
        main_layout.add_widget(title_label)

        # Подзаголовок с фамилиями
        subtitle_label = Label(
            text="Разработчики: Денеко + Синякин",
            font_size='14sp',
            size_hint_y=None,
            height=30,
            color=(0.4, 0.4, 0.4, 1)
        )
        main_layout.add_widget(subtitle_label)

        # Поле для ввода email
        self.email_input = TextInput(
            hint_text="Введите email (например: user@example.ru)",
            multiline=False,
            size_hint_y=None,
            height=40,
            font_size='16sp',
            background_color=(1, 1, 1, 1),
            foreground_color=(0.2, 0.2, 0.2, 1)
        )
        main_layout.add_widget(self.email_input)

        # Кнопка проверки
        self.check_button = Button(
            text="Проверить Email",
            size_hint_y=None,
            height=50,
            font_size='18sp',
            background_color=(0.2, 0.6, 0.8, 1),
            color=(1, 1, 1, 1)
        )
        self.check_button.bind(on_press=self.validate_email)
        main_layout.add_widget(self.check_button)

        # Прокручиваемая область для результатов
        scroll_view = ScrollView(size_hint=(1, 1))

        self.result_label = Label(
            text="Здесь будут отображены результаты проверки...",
            font_size='16sp',
            size_hint_y=None,
            text_size=(400, None),
            valign='top',
            halign='left',
            color=(0.2, 0.2, 0.2, 1),
            markup=True
        )
        self.result_label.bind(texture_size=self._update_label_height)

        scroll_view.add_widget(self.result_label)
        main_layout.add_widget(scroll_view)

        return main_layout

    def _update_label_height(self, instance, value):
        instance.height = instance.texture_size[1]

    def validate_email(self, instance):
        """Полная проверка email с определением домена и рекомендациями"""
        email = self.email_input.text.strip()

        if not email:
            self.result_label.text = "[color=ff0000]❌ Ошибка: Поле email не может быть пустым[/color]"
            return

        # Проверка наличия @
        if '@' not in email:
            self.result_label.text = "[color=ff0000]❌ Ошибка: Email должен содержать символ @[/color]"
            return

        # Проверка количества @
        if email.count('@') > 1:
            self.result_label.text = "[color=ff0000]❌ Ошибка: Email должен содержать только один символ @[/color]"
            return

        # Разделение на локальную часть и домен
        parts = email.split('@')
        if len(parts) != 2:
            self.result_label.text = "[color=ff0000]❌ Ошибка: Неверный формат email[/color]"
            return

        local_part, domain = parts

        # Проверка длины локальной части
        if len(local_part) < 1:
            self.result_label.text = "[color=ff0000]❌ Ошибка: Локальная часть email слишком короткая[/color]"
            return

        # Проверка длины домена
        if len(domain) < 3:
            self.result_label.text = "[color=ff0000]❌ Ошибка: Домен слишком короткий[/color]"
            return

        # Проверка наличия точки в домене
        if '.' not in domain:
            self.result_label.text = "[color=ff0000]❌ Ошибка: Домен должен содержать точку[/color]"
            return

        # Проверка, что домен не заканчивается точкой
        if domain.endswith('.'):
            self.result_label.text = "[color=ff0000]❌ Ошибка: Домен не может заканчиваться точкой[/color]"
            return

        # Проверка, что точка после @
        if '@' in email and '.' in email:
            at_position = email.find('@')
            dot_position = email.find('.', at_position)
            if dot_position == -1:
                self.result_label.text = "[color=ff0000]❌ Ошибка: Точка должна быть после символа @[/color]"
                return

        # --- ДОПОЛНЕНИЯ СТУДЕНТА Б ---
        # Определение доменной зоны и рекомендаций
        result_text = f"""[color=00aa00]✅ Email '{email}' прошел проверку[/color]

[b]Анализ email:[/b]
• Локальная часть: {local_part}
• Домен: {domain}

"""

        # Определение доменной зоны
        domain_zones = {
            '.ru': 'Россия',
            '.su': 'Россия',
            '.рф': 'Россия',
            '.com': 'США',
            '.net': 'США',
            '.org': 'Международный',
            '.de': 'Германия',
            '.fr': 'Франция',
            '.uk': 'Великобритания',
            '.ua': 'Украина',
            '.by': 'Беларусь',
            '.kz': 'Казахстан',
            '.cn': 'Китай',
            '.jp': 'Япония',
            '.in': 'Индия',
            '.br': 'Бразилия'
        }

        # Список подозрительных доменов
        suspicious_domains = ['.xyz', '.top', '.info', '.biz', '.online', '.site', '.club']

        # Проверка на подозрительные домены
        is_suspicious = False
        for suspicious in suspicious_domains:
            if domain.endswith(suspicious):
                is_suspicious = True
                result_text += f"[color=ff5500]⚠️ ВНИМАНИЕ: Обнаружен подозрительный домен '{suspicious}'[/color]\n\n"
                break

        # Определение страны по доменной зоне
        country_found = None
        for zone, country in domain_zones.items():
            if domain.endswith(zone):
                country_found = country
                result_text += f"🌍 [b]Страна домена:[/b] {country}\n"
                result_text += f"📊 [b]Доменная зона:[/b] {zone}\n\n"
                break

        if not country_found:
            result_text += "🌍 [b]Страна домена:[/b] Неизвестно\n\n"

        # Рекомендации в зависимости от страны
        result_text += "[b]🔐 Рекомендации по безопасности:[/b]\n"

        if is_suspicious:
            result_text += """• ⚠️ Этот домен часто используется для спама и фишинга
• ❌ Не вводите личные данные на сайтах с таким доменом
• 🔒 Особенно тщательно проверяйте отправителей\n"""
        elif country_found == 'Россия':
            result_text += """• ✅ Для российских пользователей рекомендуем двухфакторную аутентификацию
• ✅ Используйте сложные пароли длиной от 12 символов
• ✅ Регулярно обновляйте пароли каждые 3 месяца
• ✅ Включайте уведомления о входе в аккаунт\n"""
        elif country_found == 'США':
            result_text += """• ✅ Используйте менеджеры паролей (LastPass, 1Password)
• ✅ Включите двухфакторную аутентификацию
• ✅ Будьте осторожны с фишингом
• ✅ Проверяйте SSL сертификаты сайтов\n"""
        elif country_found == 'Германия':
            result_text += """• ✅ Немецкие домены обычно безопасны
• ✅ Рекомендуем стандартные меры безопасности
• ✅ Проверяйте политику конфиденциальности сайтов
• ✅ Используйте VPN при необходимости\n"""
        else:
            result_text += """• ⚠️ Неизвестный или международный домен
• 🔒 Используйте базовые меры безопасности
• 👁️ Будьте внимательны к подозрительным письмам
• 🔍 Проверяйте отправителя перед ответом\n"""

        result_text += "\n[b]📋 Общие рекомендации:[/b]\n"
        result_text += "• Всегда проверяйте адрес отправителя\n"
        result_text += "• Не переходите по подозрительным ссылкам\n"
        result_text += "• Обновляйте антивирусное ПО\n"
        result_text += "• Используйте разные пароли для разных сервисов"

        self.result_label.text = result_text

    def get_domain_zone(self, domain):
        """Определение доменной зоны"""
        common_zones = ['.com', '.ru', '.org', '.net', '.de', '.fr', '.uk', '.ua', '.by', '.kz']
        for zone in common_zones:
            if domain.endswith(zone):
                return zone
        return None


if __name__ == '__main__':
    EmailValidatorApp().run()