from kivy.app import App
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager
from login import Login

Window.size = (480, 800)

class Interface(ScreenManager):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        login = Login()
        self.add_widget(login)

class NumberApp(App):
    pass

NumberApp().run()