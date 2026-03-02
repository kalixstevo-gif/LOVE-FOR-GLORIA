import streamlit as st
import random

# 1. Setup the Look (Mobile-friendly)
st.set_page_config(page_title="For Glosh ❤️", page_icon="🌹")

# Styling the text
st.markdown("<h1 style='text-align: center; color: #FF1493;'>For My Glosh ❤️</h1>", unsafe_allow_html=True)

reasons = [
    "Glosh, your smile lights up my world! ✨",
    "Every moment with you is a blessing, Glosh.",
    "Glosh, you are the smartest person I know. 🧠",
    "I love how kind your heart is, Glosh. ❤️",
    "You make me the happiest man alive, Glosh! 🏆"
]

# 2. The Button
if st.button('Click for a surprise, Glosh!', use_container_width=True):
    flower = random.choice(["🌹", "🌸", "🌷", "🌻", "🌺", "💍"])
    st.write(f"<h1 style='text-align: center;'>{flower}</h1>", unsafe_allow_html=True)
    st.write(f"<h3 style='text-align: center; color: #AD1457;'>{random.choice(reasons)}</h3>", unsafe_allow_html=True)
    st.balloons() # This adds a celebration effect on her phone!
