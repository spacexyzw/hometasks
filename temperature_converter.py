import tkinter as tk

def show(sentence, color="red"):
    result.config(text=sentence, fg="red")

def calculate(mode):
    text = entry.get().replace(",",".").strip()

    if text == "q":
        root.destroy()
        return
    try:
        number = float(text)
    except ValueError:
        show("Введіть числове значення")
        return

    if mode == "c2f":
        converted = number*9/5+32
        result.config(text=f"{number} °C = {round(converted,1)}°F",fg="black")
    elif mode =="f2c":
        converted = (number-32)*5/9
        result.config(text=f"{number} °F = {round(converted,1)}°C",fg="black")

    

root = tk.Tk()

root.title("Конвертер температури")

label = tk.Label(text="Введіть температуру ", font=("Arial", 12))
label.grid(row=1, column=0, columnspan=1, padx=8, pady=8)

entry = tk.Entry()
entry.grid(row=1, column=2, columnspan=2, padx=8, pady=8)

button_c2f = tk.Button(text="°C → °F", command = lambda: calculate("c2f"))
button_c2f.grid(row=3, column=0, columnspan=2, padx=8, pady=8)

button_f2c = tk.Button(text="°F → °C", command = lambda: calculate("f2c"))
button_f2c.grid(row=3, column=1, columnspan=2, padx=8, pady=8)

result = tk.Label(text="Тут буде результат", font=("Arial", 12))
result.grid(row=5, columnspan=3, padx=8, pady=8)

label = tk.Label(text="Щоб вийти з програми, нажміть q", font=("Arial", 8))
label.grid(row=6, column=1, columnspan=2, padx=8, pady=8)

root.bind("<Return>", lambda event: calculate("c2f"))
root.bind("<Escape>", lambda event: root.destroy())
entry.focus()

root.mainloop()