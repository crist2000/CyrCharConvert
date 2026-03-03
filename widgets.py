import tkinter as tk
import constants as const


if __name__ == '__main__':
    print("Not runnable file. Run main.py instead")
else:

    def make_main(size:str, title:str, color:str, resizable = True):
        form = tk.Tk()
        form.geometry(size)
        form.title(title)
        form.resizable(resizable, resizable)
        form.configure(bg = color)

        return form

    class Label:
        lable = None

        def __init__(self, window: object, text: str, bgcolor: str, x: int, y: int, font: tuple):
            self.lable = tk.Label(window, text= text, font= font, bg= bgcolor, justify="left", pady=10)
            self.lable.place(x=x, y=y)

        def clear(self):
            self.lable.config(text = "")

        def setTxt(self, txt: str):
            self.lable.config(text = txt)

    class Button:
        btn = None

        def __init__(self, window: object, text: str, bgcolor: str, x: int, y: int, cmd: callable):
            btn = tk.Button(window, text= text, bg= bgcolor)
            btn.config(activebackground= "green", command= cmd)
            btn.place(x=x, y=y, width = const.btn_size[const.width], height = const.btn_size[const.height])

    class Entry:
        entry = None

        def __init__(self, window: object, x: int, y: int): #, font: tuple
            self.entry = tk.Entry(window)
            self.entry.config(width=10, justify="left")
            self.entry.place(x=x, y=y)
            self.entry.place(x=x, y=y)

        def getText(self):
            return self.entry.get()

        def clear(self):
            self.entry.delete(0, 'end')

    class Text:
        text = None
        count = 0

        def char_count(self, dummy: str):
            str_cur = self.getText()
            strlen = len(str_cur)

        def __init__(self, window: object, bgcolor: str, x: int, y: int, font: tuple):
            self.text = tk.Text(window, height= const.txtarea_size[const.height], width= const.txtarea_size[const.width], font= font, bg= bgcolor)
            self.text.configure(state='normal')
            self.text.place(x=x, y=y)
            #self.text.bind('<KeyPress>', self.char_count)
            #self.text.bind('<KeyRelease>', self.char_count)

        def getText(self):
            return self.text.get("1.0", tk.END)

        def setText(self, txt: str):
            self.text.insert(tk.END, txt)

        def clear(self):
            self.text.delete("1.0", 'end')

        def bingkey(self, key : str, action: callable):
            self.text.bind(key, action)