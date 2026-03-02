import customtkinter as ctk
import random

# 1. Setup the Window
app = ctk.CTk()
app.geometry("400x500")
app.title("For My Glosh ❤️")
app.configure(fg_color="#FFF0F5") # Lavender Blush

# 2. Glosh's Personal Messages
reasons = [
    "Glosh, your smile lights up my world! ✨",
    "Every moment with you is a blessing, Glosh.",
    "Glosh, you are the smartest person I know. 🧠",
    "I love how kind your heart is, Glosh. ❤️",
    "You make me the happiest man alive, Glosh! 🏆"
]

# 3. The Action
def send_love():
    # Pick a random flower and reason
    flower = random.choice(["🌹", "🌸", "🌷", "🌻", "🌺", "💍"])
    reason = random.choice(reasons)
    
    # Update the screen
    main_label.configure(text=flower)
    msg_label.configure(text=reason)

# 4. The "Body" (UI)
main_label = ctk.CTkLabel(app, text="❤️", font=("Arial", 100), text_color="#FF1493")
main_label.pack(pady=40)

msg_label = ctk.CTkLabel(app, text="Tap for a surprise, Glosh!", 
                         font=("Arial", 18, "italic"), text_color="#AD1457", 
                         wraplength=300)
msg_label.pack(pady=20)

btn = ctk.CTkButton(app, text="A Gift for Glosh", command=send_love, 
                    fg_color="#FF69B4", hover_color="#FF1493", 
                    corner_radius=20, font=("Arial", 16, "bold"))
btn.pack(pady=30)

# 5. Run it
app.mainloop()
