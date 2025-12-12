import customtkinter as ctk
import pycountry
from tkcalendar import DateEntry
import tkinter as tk
from translation import translations
from tkinter import filedialog
from PIL import Image, ImageTk
import re


def upload_photo():
    # Open a file dialog to select an image
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp")])
    if file_path:
        try:
            # Load the image with Pillow
            img = Image.open(file_path)

            # Resize the image to a fixed size (e.g., 400x300)
            fixed_width, fixed_height = 250, 200
            img_resized = img.resize((fixed_width, fixed_height), Image.Resampling.LANCZOS)

            # Convert the resized image to a CTkImage
            photo = ctk.CTkImage(light_image=img_resized, size=(fixed_width, fixed_height))

            # Update the Label widget to display the image
            image_label.configure(image=photo, text="")  # Remove placeholder text
            image_label.image = photo  # Keep a reference to avoid garbage collection
        except Exception as e:
            # Handle any errors while loading the image
            print(f"Error loading image: {e}")


current_language = "en"  # Default language


def update_language(lang):
    global current_language
    current_language = lang  # Update the global variable

    # Update text in all labels, buttons, and other widgets
    personal_info_label.configure(text=translations[lang]["personal_info"])
    full_name_label.configure(text=translations[lang]["full_name"])
    mother_name_label.configure(text=translations[lang]["mother_name"])
    dob_label.configure(text=translations[lang]["dob"])
    place_of_birth_label.configure(text=translations[lang]["place_of_birth"])
    nationality_menu_label.configure(text=translations[lang]["previous_nationality"])
    present_nationality_label.configure(text=translations[lang]["present_nationality"])
    marital_status_label.configure(text=translations[lang]["marital_status"])
    sex_label.configure(text=translations[lang]["sex"])
    sex_male.configure(text=translations[lang]["male"])
    sex_female.configure(text=translations[lang]["female"])
    next_button1.configure(text=translations[lang]["next"])
    marital_status_menu.configure(values=translations[lang]["marital_status_values"])
    marital_status_menu.set(translations[lang]["marital_status_values"][0])

    # Rearrange grid layout based on language
    if current_language == "ar":
        # Update all label text and reposition widgets
        for widget in personal_info_frame.winfo_children():
            if isinstance(widget, ctk.CTkLabel):  # If widget is a label
                widget.configure(column=1 if current_language == "ar" else 0, sticky="e")
            elif isinstance(widget, ctk.CTkEntry):  # If widget is an entry
                widget.configure(column=0 if current_language == "ar" else 1, sticky="w")


# Initialize the main application window
app = ctk.CTk()
app.geometry("800x600")
app.title("Visa Application Form")
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

# Logo and Header
label_text = ctk.CTkLabel(
    app,
    text=" \nسفارة المملكة العربية السعودية      "
         "\nالقسم القنصلي  "
         "\nEmbassy of the Kingdom of Saudi Arabia"
         "\nConsular Section",
    font=('Noto Sans', 25)
)
label_text.grid(row=0, column=1, padx=90, pady=20)

# Load logo image and convert to CTkImage
logo_image = Image.open("logo_app after removing BG.png")
resized_logo_image = logo_image.resize((90, 90), Image.LANCZOS)
tk_logo_image = ctk.CTkImage(light_image=resized_logo_image, dark_image=resized_logo_image, size=(110, 110))

label_logo_image = ctk.CTkLabel(app, image=tk_logo_image, text="")
label_logo_image.grid(row=0, column=0, padx=20, pady=20)

# Configure grid layout for the app
app.grid_rowconfigure(4, weight=1)  # Center vertically
app.grid_columnconfigure(1, weight=1)  # Center horizontally
app.grid_columnconfigure(1, weight=1)


# Function to switch between frames
def show_frame(f):
    f.tkraise()


# Define the frames for each section
personal_info_frame = ctk.CTkFrame(app)
contact_info_frame = ctk.CTkFrame(app)
passport_info_frame = ctk.CTkFrame(app)
travel_info_frame = ctk.CTkFrame(app)
family_members_info_frame = ctk.CTkFrame(app)
last_validation_frame = ctk.CTkFrame(app)
official_use_only_frame = ctk.CTkFrame(app)
official_use_validation_frame = ctk.CTkFrame(app)

# Grid all frames in the same location to layer them
for frame in (
        personal_info_frame, contact_info_frame, passport_info_frame, travel_info_frame, family_members_info_frame,
        last_validation_frame, official_use_only_frame, official_use_validation_frame):
    frame.grid(row=1, column=0, columnspan=2, sticky="nsew")

# Personal Information Page
personal_info_label = ctk.CTkLabel(personal_info_frame, text="Personal Information", font=("Arial", 24))
personal_info_label.pack(pady=20)

# Centering the inner frame
entry_frame1 = ctk.CTkFrame(personal_info_frame, fg_color=None, width=600, height=400)
entry_frame1.pack(anchor="center", padx=20, pady=20)  # Center the inner frame

# Personal Info Entries
original_border_color = "gray"
full_name_label = ctk.CTkLabel(entry_frame1, text="Full Name:", font=("Arial", 20))
full_name_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
full_name_entry = ctk.CTkEntry(entry_frame1,
                               width=400,
                               height=40,
                               font=("Arial", 18),
                               fg_color="white",
                               corner_radius=10,
                               placeholder_text="Enter your name",
                               border_color=original_border_color)
full_name_entry.grid(row=0, column=1, padx=5, pady=5)


# Function to validate the name input
def validate_name_input(name):
    return len(name) >= 3 and all(char.isalpha() or char.isspace() for char in name)


mother_name_label = ctk.CTkLabel(entry_frame1, text="Mother's Name:", font=("Arial", 20))
mother_name_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")
mother_name_entry = ctk.CTkEntry(entry_frame1,placeholder_text="Enter your Mother's Name", width=400, height=40, font=("Arial", 18), fg_color="white",
                                 corner_radius=10)
mother_name_entry.grid(row=1, column=1, padx=5, pady=5)

dob_label = ctk.CTkLabel(entry_frame1, text="Date of Birth:", font=("Arial", 20))
dob_label.grid(row=2, column=0, padx=5, pady=5, sticky="w")
dob_entry = DateEntry(
    entry_frame1,
    width=30,
    background="white",
    foreground="black",
    font=("Arial", 34),
    borderwidth=1,
    date_pattern="dd/MM/yyyy"
)
dob_entry.grid(row=2, column=1, padx=5, pady=5)

nationalities = [country.name for country in pycountry.countries]
nationality_menu_label = ctk.CTkLabel(entry_frame1, text="Previous nationality:", font=("Arial", 20))
nationality_menu_label.grid(row=4, column=0, padx=5, pady=5, sticky="w")
nationality_menu_entry = ctk.CTkOptionMenu(
    entry_frame1,
    values=nationalities,
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
nationality_menu_entry.grid(row=4, column=1, padx=5, pady=5)

place_of_birth_label = ctk.CTkLabel(entry_frame1, text="Place of Birth:", font=("Arial", 20))
place_of_birth_label.grid(row=3, column=0, padx=5, pady=5, sticky="w")
place_of_birth_menu = ctk.CTkOptionMenu(
    entry_frame1,
    values=nationalities,
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
place_of_birth_menu.grid(row=3, column=1, padx=5, pady=5)

# Present Nationality
present_nationality_label = ctk.CTkLabel(entry_frame1, text="Present nationality:", font=("Arial", 20))
present_nationality_label.grid(row=5, column=0, padx=5, pady=5, sticky="w")
present_nationality_menu = ctk.CTkOptionMenu(
    entry_frame1,
    values=nationalities,
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
present_nationality_menu.grid(row=5, column=1, padx=5, pady=5)

# Marital Status
marital_status_label = ctk.CTkLabel(entry_frame1, text="Marital Status:", font=("Arial", 20))
marital_status_label.grid(row=6, column=0, padx=5, pady=5, sticky="w")
marital_status_menu = ctk.CTkOptionMenu(
    entry_frame1,
    values=["Single", "Married", "Divorced", "Widowed"],
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
marital_status_menu.grid(row=6, column=1, padx=5, pady=5)

# Sex Selection (Radio Buttons)
sex_label = ctk.CTkLabel(entry_frame1, text="Sex:", font=("Arial", 20))
sex_label.grid(row=7, column=0, padx=5, pady=5, sticky="w")
sex_var = ctk.StringVar(value="Male")  # Default selection
sex_male = ctk.CTkRadioButton(entry_frame1, text="Male", variable=sex_var, value="Male", font=("Arial", 20))
sex_male.grid(row=7, column=1, padx=5, pady=5, sticky="w")
sex_female = ctk.CTkRadioButton(entry_frame1, text="Female", variable=sex_var, value="Female", font=("Arial", 20))
sex_female.grid(row=7, column=1, padx=80, pady=5, sticky="w")

next_button1 = ctk.CTkButton(personal_info_frame, text="Next",
                             command=lambda: my_check(frame=entry_frame1, nexet_frame=contact_info_frame),
                             font=("Arial", 20))
next_button1.pack(pady=20)


# Function to show the popup menu
def show_language_menu(event):
    menu_width = 120  # Approximate menu width (adjust as needed)
    menu_x = event.x_root - menu_width  # Shift the menu to the left
    menu_y = event.y_root  # Y-position remains the same
    language_menu.tk_popup(menu_x, menu_y)


# Top-Right Corner Placement
globe_icon_frame = ctk.CTkFrame(personal_info_frame, fg_color="transparent")
globe_icon_frame.place(relx=1.0, rely=0.0, anchor="ne", x=-20, y=20)
# Globe Icon Button
globe_image = ctk.CTkImage(Image.open("logo_tra removing BG.png"), size=(40, 40))
globe_button = ctk.CTkButton(
    globe_icon_frame,
    text="",
    image=globe_image,
    command=lambda: None,  # This will be handled by right-click event
    fg_color="transparent",
    hover_color="lightgray",
    width=10,
    height=10
)
globe_button.pack()

# Popup Menu for Language Selection
language_menu = tk.Menu(globe_button, tearoff=0)
language_menu.config(font=("Helvetica", 20))  # Create a popup menu
languages = {"English": "en", "Français": "fr", "عربي": "ar"}

for name, code in languages.items():
    language_menu.add_command(label=name, command=lambda c=code: update_language(c))

# Bind Right-Click (or Left-Click) to Show Popup
globe_button.bind("<Button-1>", show_language_menu)  # Left-click event

globe_icon_frame3 = ctk.CTkFrame(contact_info_frame, fg_color="transparent")
globe_icon_frame3.place(relx=1.0, rely=0.0, anchor="ne", x=-20, y=20)
globe_image = ctk.CTkImage(Image.open("logo_tra.png"), size=(40, 40))
globe_button = ctk.CTkButton(
    globe_icon_frame3,
    text="",
    image=globe_image,
    command=lambda: None,  # This will be handled by right-click event
    fg_color="transparent",
    hover_color="lightgray",
    width=10,
    height=10
)
globe_button.pack()

globe_icon_frame4 = ctk.CTkFrame(passport_info_frame, fg_color="transparent")
globe_icon_frame4.place(relx=1.0, rely=0.0, anchor="ne", x=-20, y=20)
globe_image = ctk.CTkImage(Image.open("logo_tra.png"), size=(40, 40))
globe_button = ctk.CTkButton(
    globe_icon_frame4,
    text="",
    image=globe_image,
    command=lambda: None,  # This will be handled by right-click event
    fg_color="transparent",
    hover_color="lightgray",
    width=10,
    height=10
)
globe_button.pack()

globe_icon_frame5 = ctk.CTkFrame(travel_info_frame, fg_color="transparent")
globe_icon_frame5.place(relx=1.0, rely=0.0, anchor="ne", x=-20, y=20)
globe_image = ctk.CTkImage(Image.open("logo_tra.png"), size=(40, 40))
globe_button = ctk.CTkButton(
    globe_icon_frame5,
    text="",
    image=globe_image,
    command=lambda: None,  # This will be handled by right-click event
    fg_color="transparent",
    hover_color="lightgray",
    width=10,
    height=10
)
globe_button.pack()

globe_icon_frame6 = ctk.CTkFrame(family_members_info_frame, fg_color="transparent")
globe_icon_frame6.place(relx=1.0, rely=0.0, anchor="ne", x=-20, y=20)
globe_image = ctk.CTkImage(Image.open("logo_tra.png"), size=(40, 40))
globe_button = ctk.CTkButton(
    globe_icon_frame6,
    text="",
    image=globe_image,
    command=lambda: None,  # This will be handled by right-click event
    fg_color="transparent",
    hover_color="lightgray",
    width=10,
    height=10
)
globe_button.pack()

globe_icon_frame7 = ctk.CTkFrame(last_validation_frame, fg_color="transparent")
globe_icon_frame7.place(relx=1.0, rely=0.0, anchor="ne", x=-20, y=20)
globe_image = ctk.CTkImage(Image.open("logo_tra.png"), size=(40, 40))
globe_button = ctk.CTkButton(
    globe_icon_frame7,
    text="",
    image=globe_image,
    command=lambda: None,  # This will be handled by right-click event
    fg_color="transparent",
    hover_color="lightgray",
    width=10,
    height=10
)
globe_button.pack()

globe_icon_frame8 = ctk.CTkFrame(official_use_only_frame, fg_color="transparent")
globe_icon_frame8.place(relx=1.0, rely=0.0, anchor="ne", x=-20, y=20)
globe_image = ctk.CTkImage(Image.open("logo_tra.png"), size=(40, 40))
globe_button = ctk.CTkButton(
    globe_icon_frame8,
    text="",
    image=globe_image,
    command=lambda: None,  # This will be handled by right-click event
    fg_color="transparent",
    hover_color="lightgray",
    width=10,
    height=10
)
globe_button.pack()


# Function to validate passport number (exactly 7 digits)
def validate_passport_number(new_value):
    if re.fullmatch(r"^\d{0,7}$", new_value):  # Allow input up to 7 digits while typing
        return True
    return False


def get_entry_values(frame):
    # Get all entry widget values in the given frame
    return [widget for widget in frame.winfo_children() if isinstance(widget, (tk.Entry, ctk.CTkEntry))]


def my_check(frame, nexet_frame):
    # Calculate the current number of rows by checking all widgets in the frame
    num_rows = max(widget.grid_info()["row"] for widget in frame.winfo_children() if "row" in widget.grid_info())

    # Add the message label dynamically based on the calculated row
    l1 = ctk.CTkLabel(frame, text=' ', font=("Arial", 20))  # Display message
    l1.grid(row=num_rows + 1, column=1, sticky="w")

    # Check for empty entries
    empty_flag = False
    for entry in get_entry_values(frame):
        if len(entry.get().strip()) == 0:
            # Simulate a red border by changing the background or text color
            entry.configure(border_color="red")
            empty_flag = True
            frame.after(3000, lambda e=entry: e.configure(border_color=original_border_color))

    if empty_flag:
        # Display error message if there are empty entries
        l1.configure(text="Fill all the entries", text_color="red")
        l1.after(3000, lambda: l1.destroy())

    elif not validate_name_input(full_name_entry.get().strip()):
        l1.configure(text="Invalid Name!.", text_color="red")
        l1.after(3000, lambda: l1.destroy())

        full_name_entry.configure(border_color="red")
        frame.after(3000, lambda: full_name_entry.configure(border_color=original_border_color))

    elif not validate_passport_number(passport_num_entry.get()):
        l1.configure(text="Invalid Passport Number!.", text_color="red")
        l1.after(3000, lambda: l1.destroy())

        passport_num_entry.configure(border_color="red")
        frame.after(3000, lambda: passport_num_entry.configure(border_color=original_border_color))
    else:
        # Move to the next frame if all fields are filled
        show_frame(nexet_frame)


# Contact Information Page
contact_info_label = ctk.CTkLabel(contact_info_frame, text="Contact Information", font=("Arial", 24))
contact_info_label.pack(pady=20)

entry_frame2 = ctk.CTkFrame(contact_info_frame, fg_color=None)
entry_frame2.pack(anchor="center", padx=20, pady=20)

Religion_label = ctk.CTkLabel(entry_frame2, text="Religion:", font=("Arial", 20))
Religion_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
religion_menu_entry = ctk.CTkOptionMenu(
    entry_frame2,
    values=["Islam", "Shia", "Sufi"],
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
religion_menu_entry.grid(row=0, column=1, padx=5, pady=5)

Sect_label = ctk.CTkLabel(entry_frame2, text="Sect.:", font=("Arial", 20))
Sect_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")
Sect_menu_entry = ctk.CTkOptionMenu(
    entry_frame2,
    values=["Hanafi(حنفي)", "Maliki(مالكي)", "Shafi'i (شافعي)", "Hanbali (حنبلي)"],
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
Sect_menu_entry.grid(row=1, column=1, padx=5, pady=5)

Profession_label = ctk.CTkLabel(entry_frame2, text="Profession:", font=("Arial", 20))
Profession_label.grid(row=2, column=0, padx=5, pady=5, sticky="w")
Profession_entry = ctk.CTkEntry(entry_frame2, placeholder_text="Enter the Profession",  width=400, height=40, font=("Arial", 18), fg_color="white",
                                corner_radius=10)
Profession_entry.grid(row=2, column=1, padx=5, pady=5)

PlaceOfIssue_label = ctk.CTkLabel(entry_frame2, text="Place of issue", font=("Arial", 20))
PlaceOfIssue_label.grid(row=5, column=0, padx=5, pady=5, sticky="w")
PlaceOfIssue_menu = ctk.CTkOptionMenu(
    entry_frame1,
    values=nationalities,
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
PlaceOfIssue_menu.grid(row=5, column=1, padx=5, pady=5)

HomeAdr_label = ctk.CTkLabel(entry_frame2, text="Home address:", font=("Arial", 20))
HomeAdr_label.grid(row=4, column=0, padx=5, pady=5, sticky="w")
HomeAdr_entry = ctk.CTkEntry(entry_frame2, placeholder_text="Enter home address", width=400, height=40, font=("Arial", 18), fg_color="white", corner_radius=10)
HomeAdr_entry.grid(row=4, column=1, padx=5, pady=5)

country_codes = {
    "Algeria": "+213",
    "United States": "+1",
    "United Kingdom": "+44",
    "France": "+33",
    "India": "+91",
    "Saudi Arabia": "+966",
    "UAE": "+971",
    "Canada": "+1",
    "Germany": "+49",
}
TelephoneNo_label = ctk.CTkLabel(entry_frame2, text="telephone No:", font=("Arial", 20))
TelephoneNo_label.grid(row=5, column=0, padx=5, pady=5, sticky="w")
TelephoneNo_entry = ctk.CTkOptionMenu(
    entry_frame2,
    values=list(country_codes.values()),
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
TelephoneNo_entry.grid(row=5, column=1, padx=5, pady=5)

BusinessAdr_label = ctk.CTkLabel(entry_frame2, text="BusinessAdr:", font=("Arial", 20))
BusinessAdr_label.grid(row=6, column=0, padx=5, pady=5, sticky="w")
BusinessAdr_entry = ctk.CTkEntry(entry_frame2, placeholder_text="Enter Business Address",  width=400, height=40, font=("Arial", 18), fg_color="white",
                                 corner_radius=10)
BusinessAdr_entry.grid(row=6, column=1, padx=5, pady=5)

Bus_TelephoneNo_label = ctk.CTkLabel(entry_frame2, text="Bus telephone No:", font=("Arial", 20))
Bus_TelephoneNo_label.grid(row=7, column=0, padx=5, pady=5, sticky="w")
Bus_TelephoneNo_entry = ctk.CTkOptionMenu(
    entry_frame2,
    values=list(country_codes.values()),
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
Bus_TelephoneNo_entry.grid(row=7, column=1, padx=5, pady=5)

previous_button2 = ctk.CTkButton(contact_info_frame, text="Previous", command=lambda: show_frame(personal_info_frame),
                                 font=("Arial", 20))
previous_button2.pack(side="left", pady=20, padx=10)

next_button2 = ctk.CTkButton(contact_info_frame, text="Next",
                             command=lambda: my_check(frame=entry_frame2, nexet_frame=passport_info_frame),
                             font=("Arial", 20))
next_button2.pack(side="right", pady=20, padx=10)

# Passport Information Page
passport_info_label = ctk.CTkLabel(passport_info_frame, text="Passport Information", font=("Arial", 24))
passport_info_label.pack(pady=20)

entry_frame3 = ctk.CTkFrame(passport_info_frame, fg_color=None)
entry_frame3.pack(anchor="center", padx=20, pady=20)

PurposeOfTravel_label = ctk.CTkLabel(entry_frame3, text="Purpose of Travel:", font=("Arial", 20))
PurposeOfTravel_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
PurposeOfTravel_entry = ctk.CTkOptionMenu(
    entry_frame3,
    values=["Work", "Transit", "Visit", "Umrah", "Residence", "Hajj", "Diplomacy"],
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
PurposeOfTravel_entry.grid(row=0, column=1, padx=5, pady=5)

passport_num_label = ctk.CTkLabel(entry_frame3, text="Passport Number:", font=("Arial", 20))
passport_num_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")
passport_num_entry = ctk.CTkEntry(entry_frame3, placeholder_text="Enter passport number",  width=400, height=40, font=("Arial", 18), fg_color="white",
                                  corner_radius=10)
passport_num_entry.grid(row=1, column=1, padx=5, pady=5)

Date_passport_issued_label = ctk.CTkLabel(entry_frame3, text="Date passport issued:", font=("Arial", 20))
Date_passport_issued_label.grid(row=2, column=0, padx=5, pady=5, sticky="w")
Date_passport_issued_entry = DateEntry(
    entry_frame3,
    width=30,
    background="white",
    foreground="black",
    font=("Arial", 34),
    borderwidth=1,
    date_pattern="dd/MM/yyyy"
)
Date_passport_issued_entry.grid(row=2, column=1, padx=5, pady=5)

PlaceOfIssue_passport_label = ctk.CTkLabel(entry_frame3, text="Place of issue", font=("Arial", 20))
PlaceOfIssue_passport_label.grid(row=3, column=0, padx=5, pady=5, sticky="w")
PlaceOfIssue_passport_menu = ctk.CTkOptionMenu(
    entry_frame3,
    values=nationalities,
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
PlaceOfIssue_passport_menu.grid(row=3, column=1, padx=5, pady=5)

Date_passport_expiry_label = ctk.CTkLabel(entry_frame3, text="Date of passport's expiry:", font=("Arial", 20))
Date_passport_expiry_label.grid(row=4, column=0, padx=5, pady=5, sticky="w")
Date_passport_expiry_entry = DateEntry(
    entry_frame3,
    width=30,
    background="white",
    foreground="black",
    font=("Arial", 34),
    borderwidth=1,
    date_pattern="dd/MM/yyyy"
)
Date_passport_expiry_entry.grid(row=4, column=1, padx=5, pady=5)

DateOfDeparture_label = ctk.CTkLabel(entry_frame3, text="Date of departure:", font=("Arial", 20))
DateOfDeparture_label.grid(row=5, column=0, padx=5, pady=5, sticky="w")
DateOfDeparture_entry = DateEntry(
    entry_frame3,
    width=30,
    background="white",
    foreground="black",
    font=("Arial", 34),
    borderwidth=1,
    date_pattern="dd/MM/yyyy"
)
DateOfDeparture_entry.grid(row=5, column=1, padx=5, pady=5)

DateOfArrival_label = ctk.CTkLabel(entry_frame3, text="Date of arrival:", font=("Arial", 20))
DateOfArrival_label.grid(row=6, column=0, padx=5, pady=5, sticky="w")
DateOfArrival_entry = DateEntry(
    entry_frame3,
    width=30,
    background="white",
    foreground="black",
    font=("Arial", 34),
    borderwidth=1,
    date_pattern="dd/MM/yyyy"
)
DateOfArrival_entry.grid(row=6, column=1, padx=5, pady=5)

duration_label = ctk.CTkLabel(entry_frame3, text="Duration of Stay in the Kingdom:", anchor="w", font=("Arial", 20))
duration_label.grid(row=7, column=0, pady=5, padx=5, sticky="w")
duration_entry = ctk.CTkEntry(entry_frame3, placeholder_text="Enter duration", width=245, height=35, font=("Arial", 18),
                              fg_color="white", corner_radius=10)
duration_entry.grid(row=7, column=1, pady=5, padx=5, sticky="w")

unit_dropdown = ctk.CTkOptionMenu(
    entry_frame3,
    values=["Days", "Weeks", "Months"],
    width=145,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
unit_dropdown.grid(row=7, column=1, pady=10, padx=10, sticky="e")

previous_button3 = ctk.CTkButton(passport_info_frame, text="Previous", command=lambda: show_frame(contact_info_frame),
                                 font=("Arial", 20))
previous_button3.pack(side="left", pady=20, padx=10)

next_button3 = ctk.CTkButton(passport_info_frame, text="Next",
                             command=lambda: my_check(frame=entry_frame3, nexet_frame=travel_info_frame),
                             font=("Arial", 20))
next_button3.pack(side="right", pady=20, padx=10)


# Callback function to toggle additional fields
def update_payment_fields():
    selected_payment = payment_var.get()
    if selected_payment == "Cheque" or selected_payment == "Receipt":
        date_label.grid(row=5, column=0, padx=5, pady=5, sticky="w")
        date_entry.grid(row=5, column=1, padx=5, pady=5, sticky="e")
        number_label.grid(row=6, column=0, padx=5, pady=5, sticky="w")
        number_entry.grid(row=6, column=1, padx=5, pady=5, sticky="w")
    else:
        date_label.grid_forget()
        date_entry.grid_forget()
        number_label.grid_forget()
        number_entry.grid_forget()


# Travel Information Page
travel_info_label = ctk.CTkLabel(travel_info_frame, text="Travel Information", font=("Arial", 24))
travel_info_label.pack(pady=20)

entry_frame4 = ctk.CTkFrame(travel_info_frame, fg_color=None)
entry_frame4.pack(anchor="center", padx=20, pady=20)

# Mode of Payment Label
payment_label = ctk.CTkLabel(entry_frame4, text="Payment Method:", font=("Arial", 20))
payment_label.grid(row=3, column=0, padx=5, pady=5, sticky="w")
payment_var = ctk.StringVar(value="Cash")
payment_menu = ctk.CTkOptionMenu(
    entry_frame4,
    values=["Cash", "Card", "Cheque", "Receipt"],
    width=400,
    height=35,
    variable=payment_var,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black',
    command=lambda _: update_payment_fields()  # Update fields on selection
)
payment_menu.grid(row=3, column=1, padx=5, pady=5)

# Additional Fields for Cheque/Receipt
date_label = ctk.CTkLabel(entry_frame4, text="at Date:", font=("Arial", 20))
date_entry = DateEntry(
    entry_frame4,
    width=30,
    background="white",
    foreground="black",
    font=("Arial", 34),
    borderwidth=1,
    date_pattern="dd/MM/yyyy",
    placeholder_text="Enter Date"
)

number_label = ctk.CTkLabel(entry_frame4, text="Number:", font=("Arial", 20))
number_entry = ctk.CTkEntry(entry_frame4, placeholder_text="Enter Number", width=400, height=40, font=("Arial", 18),
                            fg_color="white", corner_radius=10)

# Initially hide additional fields
date_label.grid_forget()
date_entry.grid_forget()
number_label.grid_forget()
number_entry.grid_forget()

name_of_mahram_label = ctk.CTkLabel(entry_frame4, text="Mahram's name", font=("Arial", 20))
name_of_mahram_label.grid(row=7, column=0, padx=5, pady=5, sticky="w")
name_of_mahram_entry = ctk.CTkEntry(entry_frame4, placeholder_text="Enter Mahram's name", width=400, height=40,
                                    font=("Arial", 18), fg_color="white", corner_radius=10)
name_of_mahram_entry.grid(row=7, column=1, padx=5, pady=5, sticky="w")


Relationship_label = ctk.CTkLabel(entry_frame4, text="Relationship:", font=("Arial", 20))
Relationship_label.grid(row=8, column=0, padx=5, pady=5, sticky="w")
Relationship_menu = ctk.CTkOptionMenu(
    entry_frame4,
    values=["father", "brother", "uncle", "maternal uncle"],
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
Relationship_menu.grid(row=8, column=1, padx=5, pady=5)

carrier_name_label = ctk.CTkLabel(entry_frame4, text="Carrier's name", font=("Arial", 20))
carrier_name_label.grid(row=9, column=0, padx=5, pady=5, sticky="w")
carrier_name_entry = ctk.CTkEntry(entry_frame4, placeholder_text="Enter Carrier's name", width=400, height=40,
                                  font=("Arial", 18), fg_color="white", corner_radius=10)
carrier_name_entry.grid(row=9, column=1, padx=5, pady=5, sticky="w")


destination_label = ctk.CTkLabel(entry_frame4, text="Destination City:", font=("Arial", 20))
destination_label.grid(row=10, column=0, padx=5, pady=5, sticky="w")
destination_menu = ctk.CTkOptionMenu(
    entry_frame4,
    values=["Mecca", "Medina", "Jeddah", "Riyadh"],
    width=400,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
destination_menu.grid(row=10, column=1, padx=5, pady=5)


# Next Button
previous_button4 = ctk.CTkButton(travel_info_frame, text="Previous", command=lambda: show_frame(passport_info_frame),
                                 font=("Arial", 20))
previous_button4.pack(side="left", pady=20, padx=10)

next_button4 = ctk.CTkButton(travel_info_frame, text="Next",
                             command=lambda: my_check(frame=entry_frame4, nexet_frame=family_members_info_frame),
                             font=("Arial", 20))
next_button4.pack(side="right", pady=20, padx=10)

# Additional Information Page
family_members_info_label = ctk.CTkLabel(family_members_info_frame, text="Dependents traveling in the same passport:",
                                         font=("Arial", 24))
family_members_info_label.pack(pady=20)

entry_frame5 = ctk.CTkFrame(family_members_info_frame, fg_color=None)
entry_frame5.pack(anchor="center", padx=20, pady=20)

headers = ["Full Name", "Sex", "Date of Birth", "Relationship"]
for col, header in enumerate(headers):
    label = ctk.CTkLabel(entry_frame5, text=header, font=("Arial", 20, "bold"))
    label.grid(row=0, column=col, padx=10, pady=10)

rows = 4
entry_fields = []
for row in range(1, rows + 1):
    row_entries = []
    for col in range(len(headers)):
        entry = ctk.CTkEntry(entry_frame5, width=200, height=40, font=("Arial", 18), fg_color="white", corner_radius=10)
        entry.grid(row=row, column=col, padx=5, pady=5, sticky="w")
        row_entries.append(entry)
    entry_fields.append(row_entries)

person_name_label = ctk.CTkLabel(entry_frame5, text="Name of company or individual in the Kingdom:", font=("Arial", 20))
person_name_label.grid(row=row + 1, column=0, padx=5, pady=5, sticky="w", columnspan=2)
person_name_entry = ctk.CTkEntry(entry_frame5, placeholder_text="Enter company or individual's name", width=400,
                                 height=40, font=("Arial", 18), fg_color="white", corner_radius=10)
person_name_entry.grid(row=row + 1, column=2, padx=5, pady=5, sticky="e", columnspan=2)

address_name_label = ctk.CTkLabel(entry_frame5, text="Address of company or individual in the Kingdom:",
                                  font=("Arial", 20))
address_name_label.grid(row=row + 2, column=0, padx=5, pady=5, sticky="w", columnspan=2)
address_name_entry = ctk.CTkEntry(entry_frame5, placeholder_text="Enter company or individual's address", width=400,
                                  height=40, font=("Arial", 18), fg_color="white", corner_radius=10)
address_name_entry.grid(row=row + 2, column=2, padx=5, pady=5, sticky="e", columnspan=2)

previous_button5 = ctk.CTkButton(family_members_info_frame, text="Previous",
                                 command=lambda: show_frame(travel_info_frame),
                                 font=("Arial", 20))
previous_button5.pack(side="left", pady=20, padx=10)

next_button5 = ctk.CTkButton(family_members_info_frame, text="Next", command=lambda: show_frame(last_validation_frame),
                             font=("Arial", 20))
next_button5.pack(side="right", pady=20, padx=10)

# last_validation_frame:
last_validation_label = ctk.CTkLabel(last_validation_frame, text="Last validation:", font=("Arial", 24))
last_validation_label.pack(pady=20)

entry_frame6 = ctk.CTkFrame(last_validation_frame, fg_color=None)
entry_frame6.pack(anchor="center", padx=20, pady=20)

checkbox_var = ctk.BooleanVar()
checkbox = ctk.CTkCheckBox(
    entry_frame6,
    text="\nThe undersigned hereby certify that all the information\n"
         "I have provided is correct. I will abide by the laws\n"
         "of the Kingdom during the period of my residence in it.",
    font=("Arial", 18, "bold"),
    variable=checkbox_var,
    onvalue=True,  # Value when checked
    offvalue=False,  # Value when unchecked
)
checkbox.grid(row=0, column=0, columnspan=2, padx=5, pady=10, sticky="w")  # Spanning text across two columns

# Name label and entry
nameLabel = ctk.CTkLabel(entry_frame6, text="Name:", font=("Arial", 20))
nameLabel.grid(row=1, column=0, padx=5, pady=5, sticky="w")
nameEntry = ctk.CTkEntry(
    entry_frame6,
    placeholder_text="Enter your name",
    width=400,
    height=40,
    font=("Arial", 18),
    fg_color="white",
    corner_radius=10
)
nameEntry.grid(row=1, column=1, padx=5, pady=5, sticky="w")

# Date label and entry
dateLabel = ctk.CTkLabel(entry_frame6, text="Enter actual date:", font=("Arial", 20))
dateLabel.grid(row=2, column=0, padx=5, pady=5, sticky="w")
dateEntry = DateEntry(
    entry_frame6,
    width=30,
    background="white",
    foreground="black",
    font=("Arial", 34),
    borderwidth=1,
    date_pattern="dd/MM/yyyy"
)
dateEntry.grid(row=2, column=1, padx=5, pady=5, sticky="e")

# Create a label to display the uploaded photo
image_label = ctk.CTkLabel(entry_frame6, width=150, height=150, fg_color="gray", text="صورة\nphoto", corner_radius=10)
image_label.grid(row=3, column=1, padx=5, pady=5, sticky="w")

# Create a button to upload photos
upload_button = ctk.CTkButton(entry_frame6, text="+ add", command=upload_photo)
upload_button.grid(row=4, column=1, padx=5, pady=5, sticky="w")

previous_button6 = ctk.CTkButton(last_validation_frame, text="Previous",
                                 command=lambda: show_frame(family_members_info_frame),
                                 font=("Arial", 20))
previous_button6.pack(side="left", pady=20, padx=10)

next_button6 = ctk.CTkButton(last_validation_frame, text="Next", command=lambda: show_frame(official_use_only_frame),
                             font=("Arial", 20))
next_button6.pack(side="right", pady=20, padx=10)

# official_use_only_frame:
official_use_only_lable = ctk.CTkLabel(official_use_only_frame, text="For official use only:",
                                       font=("Arial", 24, "bold", "underline"))
official_use_only_lable.pack(pady=20)

entry_frame7 = ctk.CTkFrame(official_use_only_frame, fg_color=None)
entry_frame7.pack(anchor="center", padx=20, pady=20)

authorization_name_label = ctk.CTkLabel(entry_frame7, text="Authorization:", font=("Arial", 20))
authorization_name_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
authorization_name_entry = ctk.CTkEntry(entry_frame7, placeholder_text="The order number used to issue the visa",
                                        width=400, height=40, font=("Arial", 18), fg_color="white", corner_radius=10)
authorization_name_entry.grid(row=0, column=1, padx=5, pady=5, sticky="e")

off_dateLabel = ctk.CTkLabel(entry_frame7, text="At the date:", font=("Arial", 20))
off_dateLabel.grid(row=1, column=0, padx=5, pady=5, sticky="w")

off_dateEntry = DateEntry(
    entry_frame7,
    width=30,
    background="white",
    foreground="black",
    font=("Arial", 34),
    borderwidth=1,
    date_pattern="dd/MM/yyyy"
)
off_dateEntry.grid(row=1, column=1, padx=5, pady=5, sticky="e")

visit_label = ctk.CTkLabel(entry_frame7, text="Visit /Work for:", font=("Arial", 20))
visit_label.grid(row=2, column=0, padx=5, pady=5, sticky="w")
visit_entry = ctk.CTkEntry(entry_frame7, placeholder_text="The order number used to issue the visa", width=400,
                           height=40, font=("Arial", 18), fg_color="white", corner_radius=10)
visit_entry.grid(row=2, column=1, padx=5, pady=5, sticky="e")

visaNO_label = ctk.CTkLabel(entry_frame7, text="Visa NO.:", font=("Arial", 20))
visaNO_label.grid(row=3, column=0, padx=5, pady=5, sticky="w")
visaNO_entry = ctk.CTkEntry(entry_frame7, placeholder_text="Visa's number", width=400, height=40, font=("Arial", 18),
                            fg_color="white", corner_radius=10)
visaNO_entry.grid(row=3, column=1, padx=5, pady=5, sticky="e")

off_dateLabel2 = ctk.CTkLabel(entry_frame7, text="the date:", font=("Arial", 20))
off_dateLabel2.grid(row=4, column=0, padx=5, pady=5, sticky="w")

off_dateEntry2 = DateEntry(
    entry_frame7,
    width=30,
    background="white",
    foreground="black",
    font=("Arial", 34),
    borderwidth=1,
    date_pattern="dd/MM/yyyy"
)
off_dateEntry2.grid(row=4, column=1, padx=5, pady=5, sticky="e")

FEE_label = ctk.CTkLabel(entry_frame7, text="FEE COLLECTED:", font=("Arial", 20))
FEE_label.grid(row=5, column=0, padx=5, pady=5, sticky="w")
FEE_entry = ctk.CTkEntry(entry_frame7, placeholder_text="Amount collected", width=400, height=40, font=("Arial", 18),
                         fg_color="white", corner_radius=10)
FEE_entry.grid(row=5, column=1, padx=5, pady=5, sticky="e")

off_payment_label = ctk.CTkLabel(entry_frame7, text="Type:", font=("Arial", 20))
off_payment_label.grid(row=6, column=0, padx=5, pady=5, sticky="w")
off_payment_var = ctk.StringVar(value="Cash")
off_payment_menu = ctk.CTkOptionMenu(
    entry_frame7,
    values=["Cash", "Card", "Cheque", "Receipt"],
    width=400,
    height=35,
    variable=payment_var,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black',
    command=lambda _: update_payment_fields()  # Update fields on selection
)
off_payment_menu.grid(row=6, column=1, padx=5, pady=5)

off_duration_label = ctk.CTkLabel(entry_frame7, text="Duration:", anchor="w", font=("Arial", 20))
off_duration_label.grid(row=7, column=0, pady=5, padx=5, sticky="w")
off_duration_entry = ctk.CTkEntry(entry_frame7, placeholder_text="Enter a Duration", width=245, height=40, font=("Arial", 18),
                                  fg_color="white", corner_radius=10)
off_duration_entry.grid(row=7, column=1, pady=5, padx=5, sticky="w")

off_unit_dropdown = ctk.CTkOptionMenu(
    entry_frame7,
    values=["Days", "Weeks", "Months"],
    width=145,
    height=35,
    font=("Arial", 18),
    fg_color="white",
    dropdown_fg_color="white",
    corner_radius=10,
    text_color='black'
)
off_unit_dropdown.grid(row=7, column=1, pady=10, padx=10, sticky="e")

previous_button7 = ctk.CTkButton(official_use_only_frame, text="Previous",
                                 command=lambda: show_frame(last_validation_frame),
                                 font=("Arial", 20))
previous_button7.pack(side="left", pady=20, padx=10)

next_button7 = ctk.CTkButton(official_use_only_frame, text="Next",
                             command=lambda: show_frame(official_use_validation_frame),
                             font=("Arial", 20))
next_button7.pack(side="right", pady=20, padx=10)

# official_use_validation_frame:
official_use_validation_lable = ctk.CTkLabel(official_use_validation_frame, text="Official use validation:",
                                             font=("Arial", 24, "bold", "underline"))
official_use_validation_lable.pack(pady=20)

entry_frame8 = ctk.CTkFrame(official_use_validation_frame, fg_color=None)
entry_frame8.pack(anchor="center", padx=20, pady=20)

consular_head_label = ctk.CTkLabel(entry_frame8, text="Head of Consular:", anchor="w",
                                   font=("Arial", 20, "bold", "underline"))
consular_head_label.grid(row=0, column=0, pady=5, padx=5, sticky="w")


def start_draw(event):
    # Store the starting point of the drawing in the canvas triggering the event
    event.widget.last_x, event.widget.last_y = event.x, event.y


def draw(event):
    # Retrieve the last position and create a line to the current position for the specific canvas
    canvas = event.widget
    canvas.create_line((canvas.last_x, canvas.last_y, event.x, event.y), fill="black", width=2)
    canvas.last_x, canvas.last_y = event.x, event.y


def clear_canvas(c):
    # Clear all the content from the specified canvas
    c.delete("all")


# Create the Canvas widget
canvas = tk.Canvas(entry_frame6, width=400, height=250, bg="white")
canvas.grid(row=3, column=0, padx=5, pady=5, sticky="w")

# Bind mouse events
canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)

# Add a clear button
clear_button = ctk.CTkButton(entry_frame6, text="Clear", fg_color="white", command=lambda: clear_canvas(canvas),
                             text_color="black")
clear_button.grid(row=4, column=0, padx=5, pady=5, sticky="w")

canvas2 = tk.Canvas(entry_frame8, width=400, height=200, bg="white")
canvas2.grid(row=1, column=0, padx=5, pady=5, sticky="w")

canvas2.bind("<Button-1>", start_draw)
canvas2.bind("<B1-Motion>", draw)

clear_button2 = ctk.CTkButton(entry_frame8, text="Clear", fg_color="white", command=lambda: clear_canvas(canvas2),
                              text_color="black")
clear_button2.grid(row=2, column=0, padx=5, pady=5, sticky="w")

checked_by_label = ctk.CTkLabel(entry_frame8, text="Checked by:", anchor="w", font=("Arial", 20, "bold", "underline"))
checked_by_label.grid(row=0, column=1, pady=5, padx=5, sticky="w")

canvas3 = tk.Canvas(entry_frame8, width=400, height=200, bg="white")
canvas3.grid(row=1, column=1, padx=5, pady=5, sticky="w")

canvas3.bind("<Button-1>", start_draw)
canvas3.bind("<B1-Motion>", draw)

clear_button3 = ctk.CTkButton(entry_frame8, text="Clear", fg_color="white", command=lambda: clear_canvas(canvas3),
                              text_color="black")
clear_button3.grid(row=2, column=1, padx=5, pady=5, sticky="w")

previous_button8 = ctk.CTkButton(official_use_validation_frame, text="Previous",
                                 command=lambda: show_frame(official_use_only_frame),
                                 font=("Arial", 20))
previous_button8.pack(side="left", pady=20, padx=10)

# Show the personal information frame initially
show_frame(personal_info_frame)

# Run the application
app.mainloop()
