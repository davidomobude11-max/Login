from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


def calculate_bmi(weight, height):
    return weight / (height ** 2)


def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obesity"


class BMIApp(App):
    def build(self):
        self.layout = BoxLayout(orientation="vertical", padding=20, spacing=10)


        self.weight_input = TextInput(
            hint_text="Enter weight (kg)", multiline=False, input_filter="float"
        )
        self.layout.add_widget(self.weight_input)


        self.height_input = TextInput(
            hint_text="Enter height (m)", multiline=False, input_filter="float"
        )
        self.layout.add_widget(self.height_input)


        calc_button = Button(text="Calculate BMI", size_hint=(1, 0.3))
        calc_button.bind(on_press=self.calculate)
        self.layout.add_widget(calc_button)


        self.bmi_label = Label(text="Your BMI will appear here")
        self.category_label = Label(text="Category will appear here")

        self.layout.add_widget(self.bmi_label)
        self.layout.add_widget(self.category_label)

        return self.layout

    def calculate(self, instance):
        try:
            weight = float(self.weight_input.text)
            height = float(self.height_input.text)
            bmi = calculate_bmi(weight, height)
            category = bmi_category(bmi)

            self.bmi_label.text = f"Your BMI is: {bmi:.2f}"
            self.category_label.text = f"Category: {category}"
        except ValueError:
            self.bmi_label.text = "Please enter valid numbers"
            self.category_label.text = ""


if __name__ == "__main__":
    BMIApp().run()


