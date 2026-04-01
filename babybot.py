import tkinter as tk
from datetime import datetime, timedelta
from tkinter import messagebox
import threading
import time

# --- Baby Schedule Intervals ---
FEED_INTERVAL = timedelta(hours=3)
NAP_INTERVAL = timedelta(hours=2)
DIAPER_INTERVAL = timedelta(hours=4)

# Last event times
last_feed = datetime.now()
last_nap = datetime.now()
last_diaper = datetime.now()


# --- Response Database ---
def generate_response(msg):
    msg = msg.lower()
    now = datetime.now()
    global last_feed, last_nap, last_diaper

    # Feeding
    if "feed" in msg or "milk" in msg:
        next_feed = FEED_INTERVAL - (now - last_feed)
        if next_feed.total_seconds() <= 0:
            last_feed = now
            return "🍼 Time for baby's feeding now!"
        else:
            return f"Next feeding in {str(next_feed).split('.')[0]}"

    # Nap
    elif "nap" in msg or "sleep" in msg:
        next_nap = NAP_INTERVAL - (now - last_nap)
        if next_nap.total_seconds() <= 0:
            last_nap = now
            return "💤 Baby might need a nap now!"
        else:
            return f"Next nap in {str(next_nap).split('.')[0]}"

    # Diaper
    elif "diaper" in msg or "poop" in msg:
        next_diaper = DIAPER_INTERVAL - (now - last_diaper)
        if next_diaper.total_seconds() <= 0:
            last_diaper = now
            return "🧷 Time to check/change the diaper!"
        else:
            return f"Next diaper check in {str(next_diaper).split('.')[0]}"

    # Development
    elif "tummy" in msg or "crawl" in msg or "sit" in msg:
        return "🧸 Encourage tummy time daily. Crawling and sitting will develop naturally!"

    # Health
    elif "fever" in msg or "sick" in msg:
        return "⚕️ Monitor baby's temperature. Contact a doctor if fever persists!"

    # Mom tips
    elif "tip" in msg or "help" in msg or "stress" in msg:
        return "💧 Tip: Stay hydrated, take short breaks, and don't forget to rest!"

    else:
        return "🤖 I can help with feeding, naps, diapers, baby development, and mom tips. Ask me anything!"


# --- Chat Functions ---
def send_message():
    user_msg = user_entry.get()
    if user_msg.strip() == "":
        return
    chat_box.config(state='normal')
    chat_box.insert(tk.END, f"You: {user_msg}\n")
    user_entry.delete(0, tk.END)
    response = generate_response(user_msg)
    chat_box.insert(tk.END, f"BabyBot: {response}\n\n")
    chat_box.config(state='disabled')
    chat_box.yview(tk.END)


# --- Automatic Timers ---
def auto_reminders():
    global last_feed, last_nap, last_diaper
    while True:
        now = datetime.now()

        # Feeding reminder
        if (now - last_feed) >= FEED_INTERVAL:
            messagebox.showinfo("Feeding Reminder", "🍼 Time to feed your baby!")
            last_feed = datetime.now()

        # Nap reminder
        if (now - last_nap) >= NAP_INTERVAL:
            messagebox.showinfo("Nap Reminder", "💤 Baby might need a nap now!")
            last_nap = datetime.now()

        # Diaper reminder
        if (now - last_diaper) >= DIAPER_INTERVAL:
            messagebox.showinfo("Diaper Reminder", "🧷 Time to check/change the diaper!")
            last_diaper = datetime.now()

        time.sleep(60)  # check every 1 minute


# --- GUI Setup ---
root = tk.Tk()
root.title("BabyBot 🤖🍼")
root.geometry("500x600")
root.config(bg="#FFFAF0")

# Title
tk.Label(root, text="BabyBot - Your Baby Helper Chatbot", font=("Arial", 16, "bold"), bg="#FFFAF0", fg="#FF4500").pack(
    pady=10)

# Chat Box
chat_box = tk.Text(root, state='disabled', width=60, height=25, bg="#FFF0F5")
chat_box.pack(pady=10)

# User Entry
user_entry = tk.Entry(root, width=40)
user_entry.pack(side=tk.LEFT, padx=10)
tk.Button(root, text="Send", command=send_message).pack(side=tk.LEFT)

# --- Start Automatic Reminder Thread ---
reminder_thread = threading.Thread(target=auto_reminders, daemon=True)
reminder_thread.start()

root.mainloop()