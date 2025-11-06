from tkinter import Tk, messagebox, font, Label, Entry, Button
import os

print('Ask the Expert - Capital Cities of the World')
root = Tk()
root.withdraw()
the_world = {}

def read_from_file():
    """Read capital cities data from file if it exists"""
    if os.path.exists('m12_capital_data.txt'):
        with open('m12_capital_data.txt') as file:
            for line in file:
                line = line.rstrip('\n')
                if '/' in line:  # Check if line contains separator
                    country, city = line.split('/', 1)  # Split only on first '/'
                    the_world[country] = city
    else:
        print("Data file not found. Starting with empty database.")

def write_to_file(country, city):
    """Write new country-city pair to file"""
    with open('m12_capital_data.txt', 'a') as file:
        file.write(f"{country}/{city}\n")

def custom_askstring(title, prompt, dialog_size="450x150", bg_color="lightblue", font_size=12, font_weight="bold"):
    """Create a custom input dialog"""
    dialog = Tk()
    dialog.title(title)
    dialog.configure(bg=bg_color)
    dialog.resizable(False, False)
    
    custom_font = font.Font(size=font_size, weight=font_weight)
    
    # Create and pack widgets
    label = Label(dialog, text=prompt, bg=bg_color, font=custom_font, wraplength=400)
    label.pack(pady=10)
    
    entry = Entry(dialog, font=custom_font, width=30)
    entry.pack(pady=5)
    
    def ok():
        dialog.result = entry.get()
        dialog.destroy()
    
    def cancel():
        dialog.result = ""
        dialog.destroy()
    
    # Button frame for better layout
    button_frame = Label(dialog, bg=bg_color)
    button_frame.pack(pady=10)
    
    ok_button = Button(button_frame, text="OK", command=ok, bg="white", font=custom_font)
    ok_button.pack(side="left", padx=5)
    
    cancel_button = Button(button_frame, text="Cancel", command=cancel, bg="white", font=custom_font)
    cancel_button.pack(side="left", padx=5)
    
    # Set dialog properties
    dialog.geometry(dialog_size)
    dialog.eval('tk::PlaceWindow . center')
    entry.focus_set()
    
    # Bind Enter key to OK button
    dialog.bind('<Return>', lambda e: ok())
    dialog.bind('<Escape>', lambda e: cancel())
    
    dialog.wait_window()
    
    try:
        return dialog.result
    except AttributeError:
        return ""

# Initialize data
read_from_file()
print(f"Loaded {len(the_world)} countries from database")
print(the_world)

# Main program loop
while True:
    query_country_input = custom_askstring(
        'Country', 
        'Type the name of a country:', 
        dialog_size="450x150", 
        bg_color="lightgreen", 
        font_size=14, 
        font_weight="bold"
    )
    
    if not query_country_input:  # User cancelled or entered empty string
        break
    
    query_country = query_country_input.strip().title()  # Better formatting
    
    if query_country in the_world:
        result = the_world[query_country]
        messagebox.showinfo('Answer', f'The capital city of {query_country} is {result}!')
    else:
        new_city = custom_askstring(
            'Teach me', 
            f'I don\'t know! What is the capital city of {query_country}?', 
            dialog_size="450x150", 
            bg_color="lightblue", 
            font_size=12, 
            font_weight="bold"
        )
        
        if new_city:  # Only add if user provided a city
            new_city = new_city.strip().title()
            the_world[query_country] = new_city
            write_to_file(query_country, new_city)
            messagebox.showinfo('Thank you!', f'I learned that the capital of {query_country} is {new_city}!')

print("Thanks for using the Capital Cities Quiz!")
root.destroy()
