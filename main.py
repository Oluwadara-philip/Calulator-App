from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class MyApp(App):
    buttons = ('1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '.')
    actions = ('+', '-', '/', 'x')
    equal = False

    def build(self):
        root = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.label = Label(
            text='',
            font_size=50,
            size_hint=(1, 0.25),
            halign='right',
            valign='middle',
            color=(1, 1, 1, 1)
        )
        self.label.bind(size=self.label.setter('text_size'))

        root.add_widget(self.label)

        layout = GridLayout(cols=4, spacing=8, size_hint=(1, 0.75))

        buttons = [
            'AC', 'Del', '/', 'x',
            '7', '8', '9', '+',
            '4', '5', '6', '-',
            '1', '2', '3', '=',
            '0', '.', ''
        ]

        for btn in buttons:
            if btn == '':
                layout.add_widget(Label())
                continue

            button = Button(
                text=btn,
                font_size=32,
                background_color=(0.2, 0.2, 0.2, 1),
                color=(1, 1, 1, 1)
            )

            if btn == '=':
                button.bind(on_press=self.calculate)
                button.background_color = (0.1, 0.6, 0.3, 1)

            if btn in ('AC', 'Del'):
                button.bind(on_press=lambda instance, value=btn: self.clear(instance, value))
                button.background_color = (0.6, 0.2, 0.2, 1)

            button.bind(on_press=lambda instance, value=btn: self.visibility(instance, value))
            layout.add_widget(button)

        root.add_widget(layout)
        return root

    def visibility(self, instance, value):

        if not self.label.text:
            self.label.text = value
            self.equal = False
            return

        last = self.label.text[-1]

        if self.equal:

            if value in self.buttons:
                self.label.text = value

            elif value in self.actions:
                self.label.text += value

            self.equal = False
            return

        if value in self.buttons:
            self.label.text += value
            return

        if value in self.actions:

            if last in self.actions:

                if value in ('+', '-'):
                    self.label.text += value
                else:
                    self.label.text = self.label.text[:-1] + value

            else:
                self.label.text += value

            return

    def calculate(self, instance):
        if not self.label.text:
            return

        if self.label.text[-1] in self.actions:
            return

        expression = self.label.text.replace('x', '*')

        try:
            self.label.text = str(eval(expression))
        except:
            self.label.text = "Error"

        self.equal = True

    def clear(self, instance, value):
        if value == 'AC':
            self.label.text = ""
        if value == 'Del':

            self.label.text = self.label.text[:-1]


MyApp().run()
