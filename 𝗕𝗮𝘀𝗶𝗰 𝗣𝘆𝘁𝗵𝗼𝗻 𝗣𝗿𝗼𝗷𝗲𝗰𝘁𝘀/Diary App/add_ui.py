import json
import os
import datetime

DIARY_FILE = "diary.json"

# Load diary if file exists
if os.path.exists(DIARY_FILE):
    with open(DIARY_FILE, "r") as f:
        diary = json.load(f)
else:
    diary = {}

# (terminal part commented out - replaced by the Streamlit UI below)
# print("⬇ My Personal Diary ⬇")
# input("Press Enter if you want us to create your own personal diary:")

# pin_choice = input("Do you want a pin in your diary or not (yes / no): ").lower()

# Function to save diary to JSON file
def save_diary():
    with open(DIARY_FILE, "w") as f:
        json.dump(diary, f, indent=4)

# (terminal part commented out - replaced by the Streamlit UI below)
# # Login with pin if chosen
# if pin_choice == "yes":
#     while True:
#         lock = input("Enter a 4-digit pin: ")
#         if len(lock) == 4 and lock.isdigit():
#             print("Pin Created Successfully")
#             break
#         else:
#             print("Invalid pin. Please enter exactly 4 digits.")

#     while True:
#         login = input("Enter your pin to login: ")
#         if login == lock:
#             print("Login Successful")
#             break
#         else:
#             print("Wrong Pin. Try again.")

# elif pin_choice == "no":
#     print("Your personal Diary with no password generated Successfully")
#     input("Press enter to begin:")

# else:
#     print("Invalid Input received! Please fill only yes or no")
#     exit()

# # Menu Loop
# menu = '''--- Menu ---
# 1. Add New Entry
# 2. View All Entries
# 3. Remove an Entry
# 4. Exit'''

# while True:
#     print("\n" + menu)
#     try:
#         choice = int(input("Enter your choice: "))
#     except ValueError:
#         print("Invalid input. Please enter a number from 1 to 4.")
#         continue

#     if choice == 1:
#         input("Press Enter if you want to begin your entry:")
#         content = input("Write Content Here: ")
#         timestamp = datetime.datetime.now().strftime("Date-%d/%m/%Y Time-%H:%M:%S")
#         diary[timestamp] = content
#         save_diary()
#         print("Diary Updated Successfully.")

#     elif choice == 2:
#         if not diary:
#             print("No entries found.")
#         else:
#             input("Press Enter to see all entries.")
#             for date, content in diary.items():
#                 print(f'''⭕ {date}
# ☑️ Content- {content}''')

#     elif choice == 3:
#         if not diary:
#             print("No entries to remove.")
#         else:
#             print("Your Entries⬇")
#             for date in diary:
#                 print(date)
#             c = input("Which entry do you want to remove? Fill exact date from your entries: ")
#             if c in diary:
#                 del diary[c]
#                 save_diary()
#                 print(f"{c} removed successfully.")
#             else:
#                 print(f"Item {c} isn't found in your entries. Please fill a valid date shown above.")

#     elif choice == 4:
#         print("Exited Successfully. Thanks for using our program.")
#         break

#     else:
#         print("Invalid choice. Please select from 1 to 4.")


#========================================================
# STREAMLIT UI (added) - Sticker Bombed style
# Install once:  pip install streamlit
# Run with:      streamlit run Diary_App.py
#========================================================

import streamlit as st


# Step 1: page settings (must be the first streamlit command)

st.set_page_config(page_title="My Personal Diary", page_icon="📔")


# Step 2: CSS for the Sticker Bombed look
# thick black outlines, white "die-cut" borders, bright colours and tilted stickers

ui_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bangers&display=swap');

/* page background: polka dots */
.stApp {
    background-color: #fff3c4;
    background-image: radial-gradient(#ff8fc7 4px, transparent 4px),
                      radial-gradient(#5ce1ff 4px, transparent 4px);
    background-size: 70px 70px;
    background-position: 0 0, 35px 35px;
}
.block-container { max-width: 800px; }

/* big title sticker + small emoji stickers */
.title-row { text-align: center; margin: 10px 0 30px 0; }
.title-sticker {
    display: inline-block;
    font-family: 'Bangers', 'Comic Sans MS', cursive;
    font-size: 44px;
    letter-spacing: 2px;
    color: #ffffff;
    text-shadow: 3px 3px 0 #111111;
    background: #ff4d6d;
    border: 4px solid #111111;
    padding: 6px 20px;
    transform: rotate(-2deg);
    box-shadow: 0 0 0 6px #ffffff, 8px 10px 0 6px #111111;
}
.emoji-sticker {
    display: inline-block;
    font-size: 38px;
    background: #ffffff;
    border: 3px solid #111111;
    border-radius: 50%;
    padding: 6px 10px;
    margin: 0 8px;
    box-shadow: 4px 5px 0 #111111;
}

/* every sticker card: black border + white die-cut edge + hard shadow */
div[class*="st-key-sticker"] {
    border: 3px solid #111111;
    border-radius: 18px;
    padding: 20px 24px;
    margin-bottom: 26px;
    box-shadow: 0 0 0 6px #ffffff, 8px 10px 0 6px rgba(0, 0, 0, 0.35);
}

/* sticker colours and tilt (the number after "sticker_c" picks the style) */
div[class*="st-key-sticker_c0"] { background: #ffe14d; transform: rotate(-1.5deg); }
div[class*="st-key-sticker_c1"] { background: #ff8fc7; transform: rotate(1.2deg); }
div[class*="st-key-sticker_c2"] { background: #5ce1ff; transform: rotate(-1deg); }
div[class*="st-key-sticker_c3"] { background: #a6f26b; transform: rotate(1.8deg); }

/* text colours inside the stickers */
div[class*="st-key-sticker"] p,
div[class*="st-key-sticker"] li,
div[class*="st-key-sticker"] label,
div[class*="st-key-sticker"] h3 {
    color: #111111;
    font-weight: 700;
}

/* input boxes */
div[data-baseweb="input"],
div[data-baseweb="textarea"],
div[data-baseweb="select"] > div {
    background: #ffffff;
    border: 3px solid #111111;
    border-radius: 12px;
}
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea { color: #111111; }

/* the form box itself: no extra border */
div[data-testid="stForm"] { border: none; padding: 0; }

/* sticker buttons */
.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: #ff4d6d;
    color: #ffffff;
    font-weight: 800;
    border: 3px solid #111111;
    border-radius: 14px;
    box-shadow: 0 0 0 4px #ffffff, 5px 6px 0 4px #111111;
    transform: rotate(-1deg);
}
.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background: #111111;
    color: #ffffff;
    transform: rotate(1deg) scale(1.04);
}

/* menu tabs */
div[data-baseweb="tab-list"] {
    background: #ffffff;
    border: 3px solid #111111;
    border-radius: 16px;
    padding: 4px;
    margin-bottom: 24px;
}
button[data-baseweb="tab"] p { color: #111111; font-weight: 800; }
div[data-baseweb="tab-highlight"] { background: #ff4d6d; height: 4px; }
</style>
"""

st.markdown(ui_css, unsafe_allow_html=True)


# Step 3: remember where the user is (stage) and the pin, because the page reruns on every click
# stages: start -> pin_choice -> (pin_create -> pin_login) or begin -> menu -> exited

if "ui_stage" not in st.session_state:
    st.session_state["ui_stage"] = "start"

if "ui_pin" not in st.session_state:
    st.session_state["ui_pin"] = ""


# Step 4: title card (only fixed text and emojis, so plain html is safe here)

st.markdown(
    '''
    <div class="title-row">
        <span class="emoji-sticker" style="transform: rotate(-12deg);">⭐</span>
        <span class="title-sticker">MY PERSONAL DIARY</span>
        <span class="emoji-sticker" style="transform: rotate(10deg);">🔥</span>
    </div>
    ''',
    unsafe_allow_html=True,
)


# Step 5: show a one-time message (like "Login Successful") if the last click saved one

if "ui_flash" in st.session_state:
    st.success(st.session_state.pop("ui_flash"))


# Step 6: show the screen for the current stage

ui_stage = st.session_state["ui_stage"]


# Screen 1 - welcome (replaces your first "Press Enter" input)

if ui_stage == "start":

    with st.container(key="sticker_c0_start"):
        st.markdown("### 📔 Welcome!")
        st.markdown("Click the button to create your own personal diary.")

        if st.button("Create my diary"):
            st.session_state["ui_stage"] = "pin_choice"
            st.rerun()


# Screen 2 - ask if the user wants a pin (replaces pin_choice input)

elif ui_stage == "pin_choice":

    with st.container(key="sticker_c1_pinchoice"):
        st.markdown("### 🔒 Pin")
        ui_pin_choice = st.radio(
            "Do you want a pin in your diary or not?",
            ["yes", "no"],
            horizontal=True,
        )

        if st.button("Continue"):
            if ui_pin_choice == "yes":
                st.session_state["ui_stage"] = "pin_create"
            else:
                st.session_state["ui_stage"] = "begin"
            st.rerun()


# Screen 3a - create a 4-digit pin

elif ui_stage == "pin_create":

    with st.container(key="sticker_c2_pincreate"):
        st.markdown("### 🔑 Create your pin")
        ui_new_pin = st.text_input("Enter a 4-digit pin", type="password", max_chars=4)

        if st.button("Create pin"):
            if len(ui_new_pin) == 4 and ui_new_pin.isdigit():
                st.session_state["ui_pin"] = ui_new_pin
                st.session_state["ui_flash"] = "Pin Created Successfully"
                st.session_state["ui_stage"] = "pin_login"
                st.rerun()
            else:
                st.error("Invalid pin. Please enter exactly 4 digits.")


# Screen 3b - login with the pin

elif ui_stage == "pin_login":

    with st.container(key="sticker_c3_pinlogin"):
        st.markdown("### 🚪 Login")
        ui_login_pin = st.text_input("Enter your pin to login", type="password", max_chars=4)

        if st.button("Login"):
            if ui_login_pin == st.session_state["ui_pin"]:
                st.session_state["ui_flash"] = "Login Successful"
                st.session_state["ui_stage"] = "menu"
                st.rerun()
            else:
                st.error("Wrong Pin. Try again.")


# Screen 3c - no pin chosen

elif ui_stage == "begin":

    with st.container(key="sticker_c1_begin"):
        st.markdown("### 🎉 All set!")
        st.markdown("Your personal Diary with no password generated Successfully")

        if st.button("Press to begin"):
            st.session_state["ui_stage"] = "menu"
            st.rerun()


# Screen 4 - the menu (4 tabs = your 4 menu options)

elif ui_stage == "menu":

    ui_tab_add, ui_tab_view, ui_tab_remove, ui_tab_exit = st.tabs(
        ["➕ Add New Entry", "📖 View All Entries", "🗑️ Remove an Entry", "🚪 Exit"]
    )

    # Menu 1 - Add New Entry

    with ui_tab_add:
        with st.container(key="sticker_c2_add"):
            st.markdown("### ✍️ New Entry")

            with st.form("ui_add_form", clear_on_submit=True):
                ui_content = st.text_area("Write Content Here", height=150)
                ui_submit = st.form_submit_button("Save Entry")

            if ui_submit:
                if ui_content.strip() == "":
                    st.warning("Please write something first.")
                else:
                    # same timestamp format as your old code
                    timestamp = datetime.datetime.now().strftime("Date-%d/%m/%Y Time-%H:%M:%S")
                    diary[timestamp] = ui_content
                    save_diary()
                    st.session_state["ui_flash"] = "Diary Updated Successfully."
                    st.rerun()

    # Menu 2 - View All Entries

    with ui_tab_view:
        if not diary:
            with st.container(key="sticker_c0_noentries"):
                st.markdown("No entries found.")
        else:
            ui_number = 0

            for date, content in diary.items():
                # the number decides the colour and tilt of each sticker (0, 1, 2, 3, 0, 1 ...)
                with st.container(key=f"sticker_c{ui_number % 4}_entry{ui_number}"):
                    st.markdown(f"**⭕ {date}**")
                    # (replace "\n" with two spaces + "\n" so line breaks are shown properly)
                    st.markdown("☑️ Content- " + content.replace("\n", "  \n"))
                ui_number += 1

    # Menu 3 - Remove an Entry

    with ui_tab_remove:
        if not diary:
            with st.container(key="sticker_c0_nothingtoremove"):
                st.markdown("No entries to remove.")
        else:
            with st.container(key="sticker_c1_remove"):
                st.markdown("### 🗑️ Remove an Entry")
                ui_remove_date = st.selectbox("Which entry do you want to remove?", list(diary.keys()))

                if st.button("Remove Entry"):
                    del diary[ui_remove_date]
                    save_diary()
                    st.session_state["ui_flash"] = f"{ui_remove_date} removed successfully."
                    st.rerun()

    # Menu 4 - Exit

    with ui_tab_exit:
        with st.container(key="sticker_c3_exit"):
            st.markdown("### 👋 Leaving?")

            if st.button("Exit Diary"):
                st.session_state["ui_stage"] = "exited"
                st.rerun()


# Screen 5 - exited

elif ui_stage == "exited":

    with st.container(key="sticker_c0_exited"):
        st.markdown("### 👋 Bye!")
        st.markdown("Exited Successfully. Thanks for using our program.")

        if st.button("Open diary again"):
            st.session_state["ui_stage"] = "start"
            st.session_state["ui_pin"] = ""
            st.rerun()