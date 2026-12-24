
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.animation import Animation
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.utils import get_color_from_hex
from datetime import datetime

RED = "#FF1744"
BG = "#09090F"
WHITE = "#F5F5F5"
GRAY = "#20202A"
GREEN = "#00E676"

Window.clearcolor = get_color_from_hex(BG)


class LockerApp(App):

    def build(self):
        self.title = "Locker Demo"
        self.unlocked = False

        root = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        self.clock_label = Label(
            text="00:00",
            font_size="56sp",
            color=get_color_from_hex(WHITE),
            size_hint=(1, 0.18)
        )

        self.date_label = Label(
            text=datetime.now().strftime("%d.%m.%Y"),
            font_size="18sp",
            color=get_color_from_hex("#AAAAAA"),
            size_hint=(1, 0.07)
        )

        self.title_label = Label(
            text="DEVICE LOCKED",
            font_size="28sp",
            bold=True,
            color=get_color_from_hex(RED),
            size_hint=(1, 0.12)
        )

        self.status = Label(
            text="DEMO LOCKER SIMULATOR",
            font_size="14sp",
            color=get_color_from_hex("#AAAAAA"),
            size_hint=(1, 0.08)
        )

        self.pin = TextInput(
            hint_text="ENTER PIN",
            password=True,
            multiline=False,
            readonly=True,
            halign="center",
            font_size="28sp",
            size_hint=(1, 0.12),
            background_color=get_color_from_hex(GRAY),
            foreground_color=get_color_from_hex(WHITE)
        )

        root.add_widget(self.clock_label)
        root.add_widget(self.date_label)
        root.add_widget(self.title_label)
        root.add_widget(self.status)
        root.add_widget(self.pin)

        keypad = GridLayout(
            cols=3,
            spacing=10,
            size_hint=(1, 0.43)
        )

        for number in [
            "1", "2", "3",
            "4", "5", "6",
            "7", "8", "9",
            "⌫", "0", "OK"
        ]:

            btn = Button(
                text=number,
                font_size="26sp",
                bold=True,
                background_normal="",
                background_color=get_color_from_hex(GRAY),
                color=get_color_from_hex(WHITE)
            )

            btn.bind(on_press=self.key_press)
            keypad.add_widget(btn)

        root.add_widget(keypad)

        exit_button = Button(
            text="EXIT DEMO",
            size_hint=(1, 0.09),
            background_normal="",
            background_color=get_color_from_hex("#501020"),
            color=get_color_from_hex(WHITE)
        )

        exit_button.bind(on_press=self.stop)
        root.add_widget(exit_button)

        Clock.schedule_interval(self.update_clock, 1)
        Clock.schedule_interval(self.glitch, 2.5)

        return root

    def update_clock(self, dt):
        self.clock_label.text = datetime.now().strftime("%H:%M")

    def glitch(self, dt):
        if self.unlocked:
            return

        anim = Animation(opacity=0.4, duration=0.08)
        anim += Animation(opacity=1, duration=0.12)
        anim.start(self.title_label)

    def key_press(self, btn):
        if self.unlocked:
            return

        key = btn.text

        if key == "⌫":
            self.pin.text = self.pin.text[:-1]

        elif key == "OK":
            self.check_pin()

        elif len(self.pin.text) < 8:
            self.pin.text += key

    def check_pin(self):
        if self.pin.text == "1234":
            self.unlocked = True
            self.title_label.text = "ACCESS GRANTED"
            self.title_label.color = get_color_from_hex(GREEN)
            self.status.text = "SIMULATION UNLOCKED"
            self.status.color = get_color_from_hex(GREEN)
            self.pin.text = ""

        else:
            self.title_label.text = "WRONG PIN!"
            self.status.text = "TRY AGAIN"
            self.pin.text = ""
            Clock.schedule_once(self.reset_text, 1.2)

    def reset_text(self, dt):
        if not self.unlocked:
            self.title_label.text = "DEVICE LOCKED"
            self.status.text = "DEMO LOCKER SIMULATOR"

    def stop(self, *args):
        App.get_running_app().stop()


LockerApp().run()
