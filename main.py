import json
import os

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

MEMORY_FILE = "brain_memory.json"


class BrainApp(App):
    def build(self):
        self.title = "My Small Brain"
        self.memory = {"chat": {}, "math": {}}
        self.load_memory()

        root = BoxLayout(orientation="vertical", padding=12, spacing=8)

        root.add_widget(Label(
            text="MY SMALL BRAIN",
            size_hint_y=None, height=42,
            font_size="22sp"
        ))

        self.question = TextInput(
            hint_text="Write a question or a math example",
            multiline=False, size_hint_y=None, height=48
        )
        root.add_widget(self.question)

        self.answer = TextInput(
            hint_text="Write the answer to teach",
            multiline=False, size_hint_y=None, height=48
        )
        root.add_widget(self.answer)

        buttons = BoxLayout(size_hint_y=None, height=48, spacing=8)
        teach = Button(text="TEACH")
        teach.bind(on_press=self.learn)
        ask = Button(text="ASK")
        ask.bind(on_press=self.reply)
        buttons.add_widget(teach)
        buttons.add_widget(ask)
        root.add_widget(buttons)

        self.result = Label(
            text="Ready to learn",
            size_hint_y=None, height=70,
            halign="center", valign="middle"
        )
        self.result.bind(size=self._fit_label)
        root.add_widget(self.result)

        self.stats = Label(
            text=self.stats_text(),
            size_hint_y=None, height=38
        )
        root.add_widget(self.stats)

        clear = Button(text="CLEAR INPUTS", size_hint_y=None, height=42)
        clear.bind(on_press=self.clear_inputs)
        root.add_widget(clear)

        note = Label(
            text="This app remembers exact examples you teach it.",
            size_hint_y=None, height=42,
            font_size="12sp"
        )
        root.add_widget(note)
        return root

    def _fit_label(self, instance, size):
        instance.text_size = size

    def load_memory(self):
        try:
            if os.path.exists(MEMORY_FILE):
                with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if isinstance(data, dict):
                    self.memory["chat"] = data.get("chat", {})
                    self.memory["math"] = data.get("math", {})
        except Exception:
            self.memory = {"chat": {}, "math": {}}

    def save_memory(self):
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.memory, f, ensure_ascii=False, indent=2)

    def stats_text(self):
        return "Learned examples: " + str(
            len(self.memory["chat"]) + len(self.memory["math"])
        )

    def learn(self, instance):
        q = self.question.text.strip().lower()
        a = self.answer.text.strip()
        if not q or not a:
            self.result.text = "Write both fields first."
            return
        self.memory.setdefault("chat", {})[q] = a
        self.save_memory()
        self.result.text = "Learned and saved."
        self.stats.text = self.stats_text()

    def reply(self, instance):
        q = self.question.text.strip().lower()
        if not q:
            self.result.text = "Write a question first."
            return
        answer = self.memory.get("chat", {}).get(q)
        if answer is None:
            answer = self.memory.get("math", {}).get(q)
        self.result.text = answer if answer is not None else "I don't know yet. Teach me first."

    def clear_inputs(self, instance):
        self.question.text = ""
        self.answer.text = ""
        self.result.text = "Ready to learn."


if __name__ == "__main__":
    BrainApp().run()
