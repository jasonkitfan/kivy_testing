from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.lang import Builder

from style import Styles

Builder.load_string("""
<CButton>:
    background_color: self.bg_color
    background_normal: ""
    on_press: root.pressed()
    on_release: root.release()
<CTextInput>:
    background_normal: ""
    background_color: self.bg_color
    padding: dp(15)
""")



class CButton(Button):
    bg_color = Styles.primary_color

    def pressed(self):
        self.background_color = (self.bg_color[0], self.bg_color[1], self.bg_color[2], 0.7)
    
    def release(self):
        self.background_color = self.bg_color

class CTextInput(TextInput):
    bg_color = Styles.textinput_bg

class SignupText(ButtonBehavior, Label):
    pass