import hashlib
import random
import string
from tkinter import colorchooser
import customtkinter as ctk
#potato
#made by yourbrojack
# 1. Window Setup
ctk.set_appearance_mode("blue")
ctk.set_default_color_theme("green")

app = ctk.CTk()
app.geometry("560x480")
app.title("All-in-One Utility Hub")
app.resizable(False, False)

# 2. Create the Tab Menu
tabview = ctk.CTkTabview(app, width=520, height=390, corner_radius=12)
tabview.pack(padx=20, pady=(15, 5))

tab_convert = tabview.add("Converter")
tab_tokens = tabview.add("Token Counter")
tab_pass = tabview.add("Password")
tab_color = tabview.add("Color Wheel")
tab_hash = tabview.add("Hash Maker")



# TAB 1: DATA CONVERTER

def convert_data(event=None):
    try:
        val = float(data_entry.get())
        factors = {"KB": 1, "MB": 1024, "GB": 1024**2, "TB": 1024**3}
        in_kb = val * factors[from_unit.get()]
        res = in_kb / factors[to_unit.get()]
        convert_result.configure(
            text=f"Result: {res:,.4g} {to_unit.get()}", text_color="#f0b94c"
        )
    except ValueError:
        convert_result.configure(
            text="Please enter a valid number!", text_color="#f0b94c"
        )


ctk.CTkLabel(
    tab_convert, text="Storage & Data Converter", font=("Arial", 18, "bold")
).pack(pady=(15, 10))

data_entry = ctk.CTkEntry(
    tab_convert, placeholder_text="Enter number (e.g. 8)", width=220
)
data_entry.pack(pady=10)
data_entry.bind("<Return>", convert_data)

unit_row = ctk.CTkFrame(tab_convert, fg_color="transparent")
unit_row.pack(pady=5)

units = ["KB", "MB", "GB", "TB"]
from_unit = ctk.CTkOptionMenu(unit_row, values=units, width=95)
from_unit.set("GB")
from_unit.pack(side="left", padx=8)

ctk.CTkLabel(unit_row, text="â†’", font=("Arial", 16, "bold")).pack(side="left")

to_unit = ctk.CTkOptionMenu(unit_row, values=units, width=95)
to_unit.set("MB")
to_unit.pack(side="left", padx=8)

ctk.CTkButton(tab_convert, text="Convert", command=convert_data, width=160).pack(
    pady=15
)

convert_result = ctk.CTkLabel(
    tab_convert, text="Result: â€”", font=("Arial", 16, "bold"), text_color="#4CC9F0"
)
convert_result.pack(pady=10)



# TAB 2: AI TOKEN & WORD COUNTER

def update_token_stats(event=None):
    text = prompt_box.get("1.0", "end-1c")
    chars = len(text)
    words = len(text.split()) if text.strip() else 0
    est_tokens = round(chars / 4)
    token_stats.configure(
        text=f"Words: {words}   |   Chars: {chars}   |   Est. Tokens: ~{est_tokens}"
    )


ctk.CTkLabel(
    tab_tokens, text="Live AI Prompt & Token Counter", font=("Arial", 18, "bold")
).pack(pady=(10, 8))

prompt_box = ctk.CTkTextbox(tab_tokens, width=460, height=200, corner_radius=8)
prompt_box.pack(pady=5)
prompt_box.bind("<KeyRelease>", update_token_stats)

token_stats = ctk.CTkLabel(
    tab_tokens,
    text="Words: 0   |   Chars: 0   |   Est. Tokens: ~0",
    font=("Arial", 14, "bold"),
    text_color="#4CC9F0",
)
token_stats.pack(pady=12)



# TAB 3: PASSWORD GENERATOR

def update_len_label(val):
    len_label.configure(text=f"Length: {int(val)} characters")


def generate_pass():
    length = int(len_slider.get())
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    pwd = "".join(random.choice(chars) for _ in range(length))
    pass_display.delete(0, "end")
    pass_display.insert(0, pwd)
    copy_status.configure(text="")


def copy_pass():
    app.clipboard_clear()
    app.clipboard_append(pass_display.get())
    copy_status.configure(text="Copied to clipboard!")


ctk.CTkLabel(
    tab_pass, text="Strong Password Generator", font=("Arial", 18, "bold")
).pack(pady=(15, 10))

len_label = ctk.CTkLabel(tab_pass, text="Length: 16 characters")
len_label.pack()

len_slider = ctk.CTkSlider(
    tab_pass, from_=8, to=32, number_of_steps=24, command=update_len_label
)
len_slider.set(16)
len_slider.pack(pady=8)

pass_display = ctk.CTkEntry(
    tab_pass, width=340, justify="center", font=("Consolas", 14)
)
pass_display.pack(pady=12)

btn_row = ctk.CTkFrame(tab_pass, fg_color="transparent")
btn_row.pack(pady=10)

ctk.CTkButton(btn_row, text="Generate", command=generate_pass, width=130).pack(
    side="left", padx=8
)
ctk.CTkButton(
    btn_row, text="Copy", command=copy_pass, width=100, fg_color="#2B9348"
).pack(side="left", padx=8)

copy_status = ctk.CTkLabel(tab_pass, text="", text_color="#80ED99")
copy_status.pack(pady=5)

generate_pass()


# TAB 4: COLOR WHEEL

def open_color_wheel():
    color = colorchooser.askcolor(title="Choose a color")
    if color[1]:
        hex_code = color[1].upper()
        rgb_vals = tuple(int(c) for c in color[0])
        color_box.configure(fg_color=hex_code)
        hex_label.configure(text=f"HEX: {hex_code}")
        rgb_label.configure(text=f"RGB: {rgb_vals}")


ctk.CTkLabel(
    tab_color, text="Color Wheel & HEX/RGB Tool", font=("Arial", 18, "bold")
).pack(pady=(12, 8))

ctk.CTkButton(
    tab_color, text="Open Color Wheel", command=open_color_wheel, width=170
).pack(pady=6)

color_box = ctk.CTkFrame(
    tab_color, width=160, height=85, corner_radius=12, fg_color="#4CC9F0"
)
color_box.pack(pady=10)

hex_label = ctk.CTkLabel(
    tab_color, text="HEX: #4CC9F0", font=("Arial", 14, "bold")
)
hex_label.pack(pady=2)

rgb_label = ctk.CTkLabel(
    tab_color, text="RGB: (76, 201, 240)", font=("Arial", 14, "bold")
)
rgb_label.pack(pady=2)

# TAB 5: HASH MAKER

def update_hash(event=None):
    text = hash_input.get().encode("utf-8")
    if not text:
        hash_output.delete(0, "end")
        return
    if hash_algo.get() == "SHA-256":
        digest = hashlib.sha256(text).hexdigest()
    else:
        digest = hashlib.md5(text).hexdigest()
    hash_output.delete(0, "end")
    hash_output.insert(0, digest)
    hash_status.configure(text="")


def copy_hash():
    if hash_output.get():
        app.clipboard_clear()
        app.clipboard_append(hash_output.get())
        hash_status.configure(text="Hash copied!")


ctk.CTkLabel(
    tab_hash, text="Offline Hash Generator", font=("Arial", 18, "bold")
).pack(pady=(12, 8))

hash_input = ctk.CTkEntry(
    tab_hash, placeholder_text="Type or paste text to hash...", width=440
)
hash_input.pack(pady=8)
hash_input.bind("<KeyRelease>", update_hash)

hash_algo = ctk.CTkSegmentedButton(
    tab_hash, values=["SHA-256", "MD5"], command=update_hash
)
hash_algo.set("SHA-256")
hash_algo.pack(pady=8)

hash_output = ctk.CTkEntry(
    tab_hash, width=460, justify="center", font=("Consolas", 11)
)
hash_output.pack(pady=10)

ctk.CTkButton(
    tab_hash, text="Copy Hash", command=copy_hash, width=130, fg_color="#2B9348"
).pack(pady=6)

hash_status = ctk.CTkLabel(tab_hash, text="", text_color="#80ED99")
hash_status.pack(pady=2)



# BOTTOM BAR: DARK / LIGHT MODE SWITCH

def toggle_theme():
    if theme_switch.get() == 1:
        ctk.set_appearance_mode("dark")
    else:
        ctk.set_appearance_mode("light")


theme_switch = ctk.CTkSwitch(app, text="Dark Mode", command=toggle_theme)
theme_switch.select()
theme_switch.pack(pady=(5, 10))

# 3. Start the App
app.mainloop()
