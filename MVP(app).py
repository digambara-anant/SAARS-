from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
import bluetooth

DATA_FILE = "data.txt"

class HomeScreen(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        self.status = Label(text="Status: Not Connected", size_hint_y=None, height=40)
        self.add_widget(self.status)

        btn_connect = Button(text="Connect Device", size_hint_y=None, height=50)
        btn_connect.bind(on_press=self.connect_bt)
        self.add_widget(btn_connect)

        btn_load = Button(text="Edit / See Saved Phone Numbers", size_hint_y=None, height=50)
        btn_load.bind(on_press=self.load_numbers)
        self.add_widget(btn_load)

        self.scroll = ScrollView()
        self.grid = GridLayout(cols=1, size_hint_y=None)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        self.scroll.add_widget(self.grid)
        self.add_widget(self.scroll)

        btn_save = Button(text="Save Changes", size_hint_y=None, height=50)
        btn_save.bind(on_press=self.save_numbers)
        self.add_widget(btn_save)

        self.inputs = []

    def connect_bt(self, instance):
        try:
            devices = bluetooth.discover_devices(duration=4, lookup_names=True)
            if devices:
                self.status.text = f"Connected to: {devices[0][1]}"
            else:
                self.status.text = "No Bluetooth device found"
        except:
            self.status.text = "Bluetooth Error"

    def load_numbers(self, instance):
        self.grid.clear_widgets()
        self.inputs.clear()

        try:
            with open(DATA_FILE, "r") as f:
                numbers = f.readlines()

            for num in numbers:
                ti = TextInput(text=num.strip(), multiline=False, size_hint_y=None, height=40)
                self.inputs.append(ti)
                self.grid.add_widget(ti)

        except FileNotFoundError:
            self.status.text = "data.txt not found"

    def save_numbers(self, instance):
        with open(DATA_FILE, "w") as f:
            for ti in self.inputs:
                f.write(ti.text + "\n")
        self.status.text = "Numbers Saved Successfully"

class SAARSApp(App):
    def build(self):
        return HomeScreen()

if __name__ == "__main__":
    SAARSApp().run()
