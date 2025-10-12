import requests
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


API_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_KEY = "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"
HEADERS = {"Authorization": f"Bearer {OPENROUTER_KEY}"}


def query_openrouter(text: str) -> str:
    payload = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [{"role": "user", "content": text}],
        "max_tokens": 1000
    }
    try:
        r = requests.post(API_URL, headers=HEADERS, json=payload, timeout=30)
        r.raise_for_status()
        data = r.json()
        return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"(error: {e})"


class ChatBotUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)


        self.scroll = ScrollView(size_hint=(1, 0.85))
        self.chat_log = BoxLayout(orientation="vertical", size_hint_y=None)
        self.chat_log.bind(minimum_height=self.chat_log.setter("height"))
        self.scroll.add_widget(self.chat_log)
        self.add_widget(self.scroll)


        input_row = BoxLayout(size_hint=(1, 0.15))
        self.input = TextInput(hint_text="Type a message...", multiline=False)
        self.send_btn = Button(text="Send", size_hint=(0.2, 1))
        self.send_btn.bind(on_press=self.send_message)
        input_row.add_widget(self.input)
        input_row.add_widget(self.send_btn)
        self.add_widget(input_row)

    def add_message(self, who, text):
        lbl = Label(
            text=f"[b]{who}:[/b] {text}",
            markup=True,
            size_hint_y=None,
            halign="left",
            valign="top"
        )

        lbl.bind(
            width=lambda *x: lbl.setter("text_size")(lbl, (lbl.width, None))
        )
        lbl.bind(texture_size=lambda *x: lbl.setter("height")(lbl, lbl.texture_size[1]))

        self.chat_log.add_widget(lbl)
        self.scroll.scroll_y = 0

    def send_message(self, _):
        msg = self.input.text.strip()
        if not msg:
            return
        self.add_message("You", msg)
        self.input.text = ""


        reply = query_openrouter(msg)
        self.add_message("Bot", reply)


class ChatBotApp(App):
    def build(self):
        return ChatBotUI()


if __name__ == "__main__":
    ChatBotApp().run()