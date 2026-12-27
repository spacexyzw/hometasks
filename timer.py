import tkinter as tk

def tick(seconds):
    if seconds == 0:
        show("Чай готовий!","green")
        return
    show(f"Залишилось: {seconds} с")
    root.after(1000, lambda: tick(seconds-1))

def start():
    text=entry.get()
    try:
        seconds=int(text)
    except ValueError:
        show("Введіть ціле число секунд","red")
        return
    if seconds <= 0:
        show("Час має бути більшим за нуль","violet")
        return
    tick(seconds)


def show(text, color="black"):
    result.config(text=text, fg=color)


root = tk.Tk()
root.title("Таймер для чаю")

label = tk.Label(root, text="Секунд:", font=("Arial", 13))
label.grid(row=0, column=0, padx=8, pady=8)

entry = tk.Entry(root, font=("Arial", 13), width=8)
entry.grid(row=0, column=1, padx=8, pady=8)

result = tk.Label(root, text="Введіть час і натисніть «Старт»", font=("Arial", 13))
result.grid(row=2, column=0, columnspan=2, padx=8, pady=8)

button = tk.Button(root, text="Старт", command=start)
button.grid(row=3, column=0, columnspan=2, padx=8, pady=8)

root.bind("<Return>", lambda event: start())

entry.focus()
root.mainloop()