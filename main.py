from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class CalculatorInterface(BoxLayout):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        self.orientation='vertical'
        self.spacing=10
        self.padding=[10,50,10,10]
    def on_button(self,instance):
        cyrrent=instance.text
        display=self.ids.display
        if cyrrent=='C':
            display.text=''
        elif cyrrent=='=':
            try:
                result=eval(display.text)
                display.text=str(result)
            except:
                display.text='Ошибка'
        else:
            display.text+=cyrrent




class CalculatorApp(App):
    def build(self):
        return CalculatorInterface()


if __name__=='__main__':
    CalculatorApp().run()




