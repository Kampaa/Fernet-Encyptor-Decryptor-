import tkinter as tk
from cryptography.fernet import Fernet
from crypto_func import normalize_key, encrypt_message, decrypt_message
# store the last saved key as a string
current_key = None
current_salt = None



def save_salt(salt):
    with open("salt.txt", "wb") as f:
        f.write(salt)

def load_salt():
    try:
        with open("salt.txt", "rb") as f:
            return f.read()
    except FileNotFoundError:
        return None

def open_get_key():
    global current_key

    win = tk.Toplevel(window)
    win.title("Get Key")
    main_x = window.winfo_x()
    main_y = window.winfo_y()
    win.geometry(f"400x200+{main_x + 50}+{main_y - 50}")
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


def open_encrypt():
    global current_key

    win = tk.Toplevel(window)
    win.title("Encrypt")
    main_x = window.winfo_x()
    main_y = window.winfo_y()
    win.geometry(f"400x200+{main_x + 50}+{main_y - 50}")

    tk.Label(win, text="Enter Key:").pack()
    entry_key = tk.Entry(win, width=50)
    entry_key.pack(pady=5)

    # autofill with saved key if exists
    if current_key:
        entry_key.insert(0, current_key)

    tk.Label(win, text="Enter Message:").pack()
    entry_msg = tk.Entry(win, width=50)
    entry_msg.pack(pady=5)

    result_label = tk.Label(win, text="", fg="blue")
    result_label.pack(pady=10)

    def do_encrypt(event=None):
        global current_salt
        try:
            user_input = entry_key.get()
            message = entry_msg.get()  
            if not user_input:
                result_label.config(text="No key entered!", fg="red")
                return
            encrypted, current_salt = encrypt_message(user_input, message)  # calls function

            if current_salt is not None:
                save_salt(current_salt)  # <--- save the salt
            result_label.config(text=encrypted.decode(), fg="blue")
            win.clipboard_clear()
            win.clipboard_append(encrypted.decode())
            entry_msg.delete(0, tk.END)
        except Exception as e:
            result_label.config(text=f"Error: {e}", fg="red")
        encrypted, current_salt = encrypt_message(user_input, message)

    tk.Button(win, text="Encrypt", command=do_encrypt).pack(pady=10)
    entry_msg.bind("<Return>", do_encrypt)


def open_decrypt():
    global current_key

    win = tk.Toplevel(window)
    win.title("Decrypt")
    main_x = window.winfo_x()
    main_y = window.winfo_y()
    win.geometry(f"400x200+{main_x + 50}+{main_y - 50}")

    tk.Label(win, text="Enter Key:").pack()
    entry_key = tk.Entry(win, width=50)
    entry_key.pack(pady=5)

    # autofill with saved key if exists
    if current_key:
        entry_key.insert(0, current_key)

    tk.Label(win, text="Enter Encrypted Message:").pack()
    entry_msg = tk.Entry(win, width=50)
    entry_msg.pack(pady=5)

    result_label = tk.Label(win, text="", fg="green")
    result_label.pack(pady=10)

    def do_decrypt(event=None):
        global current_salt
        try:
            user_input = entry_key.get()
            encrypted = entry_msg.get().encode()
            #passing the salt rofla
            
            current_salt = load_salt()  # <--- load saved salt
            if current_salt is None:
                result_label.config(text="No salt found!", fg="red")
                return
            
            decrypted = decrypt_message(user_input, encrypted, current_salt)  
            result_label.config(text=decrypted, fg="green")
            win.clipboard_clear()
            win.clipboard_append(decrypted)
            entry_msg.delete(0, tk.END)
        except Exception as e:
            result_label.config(text=f" Error: {e}", fg="red")

    tk.Button(win, text="Decrypt", command=do_decrypt).pack(pady=10)
    entry_msg.bind("<Return>", do_decrypt)


# --- main window ---
window = tk.Tk()
window.title("Encryption Program")
window.geometry("300x200")

tk.Label(window, text="Choose an option:").pack(pady=20)

tk.Button(window, text="Get Key", width=20, command=open_get_key).pack(pady=5)
tk.Button(window, text="Encrypt", width=20, command=open_encrypt).pack(pady=5)
tk.Button(window, text="Decrypt", width=20, command=open_decrypt).pack(pady=5)

window.mainloop()
