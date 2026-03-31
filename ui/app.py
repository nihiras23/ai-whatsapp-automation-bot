import tkinter as tk
from threading import Thread

from bot.whatsapp import start_bot, stop_bot

# UI setup
root = tk.Tk()
root.title("AI WhatsApp Bot")
root.geometry("300x250")

tk.Label(root, text="AI WhatsApp Bot", font=("Arial", 14)).pack(pady=10)

mode_var = tk.StringVar(value="casual")

tk.Label(root, text="Select Mode").pack()
tk.OptionMenu(root, mode_var, "casual", "formal", "funny").pack()

# Start button function
def start():
    status_label.config(text="Status: Running")
    bot_thread = Thread(target=start_bot, args=(mode_var.get(),))
    bot_thread.daemon = True
    bot_thread.start()

# Stop button function
def stop():
    stop_bot()
    status_label.config(text="Status: Stopped")

start_btn = tk.Button(root, text="Start Bot", command=start)
start_btn.pack(pady=5)

stop_btn = tk.Button(root, text="Stop Bot", command=stop)
stop_btn.pack(pady=5)

status_label = tk.Label(root, text="Status: Stopped")
status_label.pack(pady=10)

root.mainloop()