from kivy.app import App

from kivy.lang import Builder

from kivy.uix.boxlayout import BoxLayout

Builder.load_file("calc.kv")

class MyLayout(BoxLayout):

    def clear_text(self):
        self.ids.calc_input.text = ''

    def remove_last(self):
        self.ids.calc_input.text = self.ids.calc_input.text[:-1]

    def button_press(self, button):
        current = self.ids.calc_input.text

        self.ids.calc_input.text = current + str(button)

    def equals(self):
        try:
            result = eval(self.ids.calc_input.text)

            self.ids.calc_input.text = str(result)
        except:
            self.ids.calc_input.text = 'Error'

class CalculatorApp(App):

    def build(self):
        return MyLayout()

if __name__ == "__main__":
    CalculatorApp().run()