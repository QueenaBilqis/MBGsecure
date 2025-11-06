from tkinter import Tk, messagebox, font, Label, Entry, Button
import os

print('Ask the Expert - Type The Word In Bahasa')
root = Tk()
root.withdraw()

the_world = {}

def read_from_file():
    """Read translations from file if it exists"""
    if os.path.exists('project_translate.txt'):
        with open('project_translate.txt') as file:
            for line in file:
                line = line.rstrip('\n')
                if '/' in line:  # Check if line contains separator
                    english, indonesia = line.split('/', 1)  # Split only on first '/'
                    the_world[english] = indonesia
    else:
        print("Data file not found. Starting with empty database.")

def write_to_file(english, indonesia):
    """Write new translation pair to file"""
    with open('project_translate.txt', 'a') as file:
        file.write(f"{english}/{indonesia}\n")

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
print(f"Loaded {len(the_world)} translations from database")
print(the_world)

# Main program loop
while True:
    query_translate_input = custom_askstring(
        'Language',
        'Type the English word to translate:',
        dialog_size="450x150",
        bg_color="lightpink",
        font_size=14,
        font_weight="bold"
    )
    
    if not query_translate_input:  # User cancelled or entered empty string
        break
    
    query_translate = query_translate_input.strip().title()  # Better formatting
    
    if query_translate in the_world:
        result = the_world[query_translate]
        messagebox.showinfo('Answer', f'The word "{query_translate}" in Bahasa Indonesia is "{result}"!')
    else:
        new_translation = custom_askstring(
            'Teach me',
            f'I don\'t know! What is "{query_translate}" in Bahasa Indonesia?',
            dialog_size="450x150",
            bg_color="lightblue",
            font_size=12,
            font_weight="bold"
        )
        
        if new_translation:  # Only add if user provided a translation
            new_translation = new_translation.strip().title()
            the_world[query_translate] = new_translation
            write_to_file(query_translate, new_translation)
            messagebox.showinfo('Thank you!', f'I learned that "{query_translate}" in Bahasa Indonesia is "{new_translation}"!')

print("Thanks for using the Bahasa Indonesia Translation Tool!")
