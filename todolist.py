import tkinter as tk

count = 0
count_completed = 0


def read_task():
    global count
    text = entry.get().strip()

    if text != "":
        listbox.insert(tk.END, text)
        count += 1
        show(f"Справ: {count}")
    else:
        show("Напишіть справу", "red")
        return

    entry.delete(0, tk.END)


def complete():
    global count_completed
    selected = listbox.curselection()

    if len(selected) == 0:
        show("Спершу виберіть справу в списку", "red")
        return

    index = selected[0]
    text = listbox.get(index)

    if text.startswith("✓ "):
        return

    listbox.delete(index)
    listbox.insert(index, "✓ " + text)
    count_completed += 1

    completed_info.config(text=f"Справ виконано: {count_completed}")
    completed_info.grid(row=6, column=0, columnspan=2, padx=8, pady=8)

    show(f"Справ: {count}")


def delete_task():
    global count, count_completed
    selected = listbox.curselection()

    if len(selected) == 0:
        show("Спершу виберіть справу в списку", "red")
        return

    index = selected[0]
    text = listbox.get(index)

    if text.startswith("✓ "):
        count_completed -= 1
        completed_info.config(text=f"Справ виконано: {count_completed}")

    listbox.delete(index)
    count -= 1
    show(f"Справ: {count}")


def show(message, chosen_color="black"):
    info.config(text=message, fg=chosen_color)


root = tk.Tk()
root.title("Справи")

entry = tk.Entry(root, font=("Arial", 12), width=30)
entry.grid(row=0, column=0, columnspan=2, padx=8, pady=8)

listbox = tk.Listbox(root, width=40, height=8, exportselection=False)
listbox.grid(row=2, column=0, columnspan=2, padx=8, pady=8)

root.columnconfigure(0, weight=1, uniform="col")
root.columnconfigure(1, weight=1, uniform="col")

button_add = tk.Button(root, text="Додати", height=2, command=read_task)
button_add.grid(row=1, column=0, columnspan=2, padx=8, pady=8, sticky="ew")

button_delete = tk.Button(root, text="Видалити", height=2, command=delete_task)
button_delete.grid(row=3, column=0, padx=8, pady=8, sticky="ew")

button_complete = tk.Button(root, text="Позначити як виконане", height=2, command=complete)
button_complete.grid(row=3, column=1, padx=8, pady=8, sticky="ew")

info = tk.Label(root, text=f"Справ: {count}", font=("Arial", 12))
info.grid(row=4, column=0, columnspan=2, padx=8, pady=8)

completed_info = tk.Label(root, text=f"Справ виконано: {count_completed}", fg="green")

entry.bind("<Return>", lambda event: read_task())

entry.focus()
root.mainloop()
