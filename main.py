from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.popup import Popup
from kivy.uix.label import Label

class BlackScreen(Widget):
    pass

class MyApp(App):
    def build(self):

        popup = Popup(
            title="Ошибка",
            content=Label(text="Ошибка при открытии"),
            size_hint=(None, None), size=(300, 200)
        )
        popup.open()

        return BlackScreen()

if __name__ == "__main__":
    MyApp().run()
