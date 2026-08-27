import tkinter as tk
from tkinter import scrolledtext
import threading
import assistant


# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()

root.title("CareVoice - Elderly Assistant")
root.geometry("600x700")
root.configure(bg="#0B1220")


# -----------------------------
# Title
# -----------------------------
title = tk.Label(
    root,
    text="CareVoice",
    font=("Arial", 28, "bold"),
    fg="white",
    bg="#0B1220"
)

title.pack(pady=20)


subtitle = tk.Label(
    root,
    text="Your personal elderly care assistant",
    font=("Arial", 12),
    fg="#CBD5E1",
    bg="#0B1220"
)

subtitle.pack()


# -----------------------------
# Conversation Area
# -----------------------------
conversation = scrolledtext.ScrolledText(
    root,
    width=55,
    height=20,
    font=("Arial", 12),
    bg="#111827",
    fg="white"
)

conversation.pack(pady=20)


conversation.insert(
    tk.END,
    "CareVoice: Hello! I am ready to help you.\n\n"
)



# -----------------------------
# Listening Function
# -----------------------------
def start_listening():

    status.config(text="Listening...")

    command = assistant.listen()


    if command:

        conversation.insert(
            tk.END,
            "You: " + command + "\n"
        )


        reply = assistant.process_command(command)


        conversation.insert(
            tk.END,
            "CareVoice: " + reply + "\n\n"
        )


        conversation.see(tk.END)


        assistant.speak(reply)


    status.config(text="Ready")



# Run listening without freezing app
def listen_thread():

    threading.Thread(
        target=start_listening,
        daemon=True
    ).start()



# -----------------------------
# Status
# -----------------------------
status = tk.Label(
    root,
    text="Ready",
    font=("Arial", 12),
    fg="#94A3B8",
    bg="#0B1220"
)

status.pack()



# -----------------------------
# Microphone Button
# -----------------------------
mic_button = tk.Button(
    root,
    text="🎤 Speak",
    font=("Arial", 18, "bold"),
    bg="#2563EB",
    fg="white",
    width=15,
    height=2,
    command=listen_thread
)

mic_button.pack(pady=20)



# -----------------------------
# Start App
# -----------------------------
root.mainloop()