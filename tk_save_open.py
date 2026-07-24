from tkinter import *
from tkinter import filedialog

app = Tk()
app.title("메모장")
app.geometry("500x400")

def open_file():
    filename = filedialog.askopenfilename(
        filetypes=[("Text File","*.txt")]
    )

    if filename:
        with open(filename, "r", encoding="utf-8") as f:
            txt.delete("1.0", END)
            txt.insert(END, f.read())

def save_file():
    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text File","*.txt")]
    )

    if filename:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(txt.get("1.0", END))

Button(app, text="열기", command=open_file).pack(side=LEFT)
Button(app, text="저장", command=save_file).pack(side=LEFT)

txt = Text(app)
txt.pack(expand=True, fill="both")

app.mainloop()