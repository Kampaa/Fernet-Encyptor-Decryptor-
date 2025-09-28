def open_get_key():
    global current_key

    win = tk.Toplevel(window)
    win.title("Get Key")
    tk.Label(win, text="Type your key or click to generate:").pack(pady=10)

    entry_key = tk.Entry(win, width=50)
    entry_key.pack(pady=5)

    status_label = tk.Label(win, text="", fg="green")
    status_label.pack(pady=5)

    def generate_key():
        key = Fernet.generate_key().decode()  # generate random key as string
        entry_key.delete(0, tk.END)
        entry_key.insert(0, key)
        win.clipboard_clear()
        win.clipboard_append(key)

    def save_key():
        global current_key
        key = entry_key.get().strip()
        if key:
            current_key = key
            win.clipboard_clear()
            win.clipboard_append(key)
            status_label.config(text="Key saved to clipboard!", fg="green")
        else:
            status_label.config(text="No key entered!", fg="red")

    tk.Button(win, text="Generate Random Key", command=generate_key).pack(pady=10)
    tk.Button(win, text="Save Key", command=save_key).pack(pady=5)