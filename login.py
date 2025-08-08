from kivy.uix.screenmanager import Screen

from kivy.lang import Builder

from style import Styles

Builder.load_string("""
#: import CButton custom_widgets
#: import CTextInput custom_widgets
#: import SignupText custom_widgets              

<Login>:
    BoxLayout:
        orientation: "vertical"
        padding: dp(20)
        BoxLayout:
            size_hint: 1, 0.35
            Image:
                source: root.image_path
        AnchorLayout:
            size_hint: 1, 0.55
            anchor_y: "top"
            BoxLayout:
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                spacing: dp(10)
                paddding: [dp(30), 0 , dp(30), 0]
                Label:
                    text: "Login to your Account"
                    color: 0, 0, 0, 1
                    font_size: "16sp"
                    halign: "left"
                    size_hint_y: None
                    size: self.texture_size
                    text_size: self.size
                CTextInput:
                    size_hint_y: None
                    height: dp(50)
                    multiline: False
                    hint_text: "Username"
                CTextInput:
                    size_hint_y: None
                    height: dp(50)
                    multiline: False
                    hint_text: "Password"
                CButton:
                    text: "Login"
                    size_hint_y: None
                    height: dp(50)
        BoxLayout:
            size_hint: 1, 0.1
            orientation: "vertical"
            Label:
                text: "Dont have an account?"
                color: 0, 0, 0, 1
                size_hint_x: None
                size: self.texture_size
            SignupText:
                text: "Signup"
                color: 0, 0, 0, 1 
                size_hint_x: None
                size: self.texture_size        
""")

class Login(Screen):
    image_path = Styles.image_path