from tkinter import *

app = Tk()
app.title("메모장")
app.geometry("500x400")

txt = Text(app)
txt.pack(expand=True, fill="both")

app.mainloop()