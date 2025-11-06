from tkinter import HIDDEN, NORMAL, Tk, Canvas

root = Tk()
root.title("Screen Pet")
c = Canvas(root, width=400, height=400, bg='lavender', highlightthickness=0)
c.pack()

# Warna pink untuk kucing
c.body_color = 'HotPink1'

# Telinga
ear_left = c.create_polygon(80, 60, 50, 10, 120, 30,
                           outline=c.body_color, fill=c.body_color, width=2)
ear_right = c.create_polygon(280, 30, 320, 60, 350, 10,
                            outline=c.body_color, fill=c.body_color, width=2)

# Bagian dalam telinga
ear_inner_left = c.create_polygon(75, 50, 60, 20, 95, 30,
                                 outline='DeepPink2', fill='DeepPink2', width=1)
ear_inner_right = c.create_polygon(305, 30, 325, 50, 340, 20,
                                  outline='DeepPink2', fill='DeepPink2', width=1)

# Badan
body = c.create_oval(35, 20, 365, 350, outline=c.body_color, fill=c.body_color)

# Mata
eye_left = c.create_oval(130, 110, 160, 170, outline='black', fill='white')
eye_right = c.create_oval(230, 110, 260, 170, outline='black', fill='white')
pupil_left = c.create_oval(140, 145, 150, 155, outline='black', fill='black')
pupil_right = c.create_oval(240, 145, 250, 155, outline='black', fill='black')

# KUMIS KUCING - Bagian kiri
whisker_left_top = c.create_line(100, 200, 50, 185, width=2, fill='black')
whisker_left_middle = c.create_line(100, 215, 45, 215, width=2, fill='black')
whisker_left_bottom = c.create_line(100, 230, 50, 245, width=2, fill='black')

# KUMIS KUCING - Bagian kanan
whisker_right_top = c.create_line(300, 200, 350, 185, width=2, fill='black')
whisker_right_middle = c.create_line(300, 215, 355, 215, width=2, fill='black')
whisker_right_bottom = c.create_line(300, 230, 350, 245, width=2, fill='black')

# Hidung
nose = c.create_polygon(195, 210, 205, 210, 200, 220, 
                       outline='DeepPink3', fill='DeepPink3')

# Mulut
mouth_normal = c.create_line(170, 250, 200, 272, 230, 250, smooth=1, width=2, state=NORMAL)
mouth_happy = c.create_line(170, 250, 200, 282, 230, 250, smooth=1, width=2, state=HIDDEN)
mouth_sad = c.create_line(170, 250, 200, 232, 230, 250, smooth=1, width=2, state=HIDDEN)

# Lidah
tongue_main = c.create_rectangle(170, 250, 230, 290, outline='red', fill='red', state=HIDDEN)
tongue_tip = c.create_oval(170, 285, 230, 300, outline='red', fill='red', state=HIDDEN)

# Pipi
cheek_left = c.create_oval(70, 180, 120, 230, outline='DeepPink2', fill='DeepPink2', state=HIDDEN)
cheek_right = c.create_oval(280, 180, 330, 230, outline='DeepPink2', fill='DeepPink2', state=HIDDEN)

# Bintik-bintik pink
spot1 = c.create_oval(80, 100, 100, 120, outline='DeepPink3', fill='DeepPink3')
spot2 = c.create_oval(300, 120, 320, 140, outline='DeepPink3', fill='DeepPink3')
spot3 = c.create_oval(150, 300, 170, 320, outline='DeepPink3', fill='DeepPink3')
spot4 = c.create_oval(250, 320, 270, 340, outline='DeepPink3', fill='DeepPink3')

def toggle_eyes():
    current_color = c.itemcget(eye_left, 'fill')
    new_color = c.body_color if current_color == 'white' else 'white'
    current_state = c.itemcget(pupil_left, 'state')
    new_state = NORMAL if current_state == HIDDEN else HIDDEN
    c.itemconfigure(pupil_left, state=new_state)
    c.itemconfigure(pupil_right, state=new_state)
    c.itemconfigure(eye_left, fill=new_color)
    c.itemconfigure(eye_right, fill=new_color)

def blink():
    toggle_eyes()
    root.after(250, toggle_eyes)
    root.after(3000, blink)

root.after(1000, blink)

def show_happy(event):
    if (20 <= event.x <= 350) and (20 <= event.y <= 350):
        c.itemconfigure(cheek_left, state=NORMAL)
        c.itemconfigure(cheek_right, state=NORMAL)
        c.itemconfigure(mouth_happy, state=NORMAL)
        c.itemconfigure(mouth_normal, state=HIDDEN)
        c.itemconfigure(mouth_sad, state=HIDDEN)
        # Kumis bergerak sedikit saat bahagia
        c.itemconfigure(whisker_left_top, width=3)
        c.itemconfigure(whisker_right_top, width=3)
        c.happy_level = 1
        return

c.bind('<Motion>', show_happy)

def hide_happy(event):
    c.itemconfigure(cheek_left, state=HIDDEN)
    c.itemconfigure(cheek_right, state=HIDDEN)
    c.itemconfigure(mouth_happy, state=HIDDEN)
    c.itemconfigure(mouth_normal, state=NORMAL)
    c.itemconfigure(mouth_sad, state=HIDDEN)
    # Kembalikan kumis normal
    c.itemconfigure(whisker_left_top, width=2)
    c.itemconfigure(whisker_right_top, width=2)
    return

c.bind('<Leave>', hide_happy)

c.happy_level = 1

def sad():
    if c.happy_level == 0:
        c.itemconfigure(mouth_happy, state=HIDDEN)
        c.itemconfigure(mouth_normal, state=HIDDEN)
        c.itemconfigure(mouth_sad, state=NORMAL)
        # Kumis turun saat sedih
        c.coords(whisker_left_top, 100, 205, 50, 195)
        c.coords(whisker_right_top, 300, 205, 350, 195)
    else:
        c.happy_level -= 1
    root.after(4000, sad)

root.after(1000, sad)

c.tongue_out = False

def toggle_tongue():
    if not c.tongue_out:
        c.itemconfigure(tongue_tip, state=NORMAL)
        c.itemconfigure(tongue_main, state=NORMAL)
        c.tongue_out = True
    else:
        c.itemconfigure(tongue_tip, state=HIDDEN)
        c.itemconfigure(tongue_main, state=HIDDEN)
        c.tongue_out = False

c.eyes_crossed = False

def toggle_pupils():
    if not c.eyes_crossed:
        c.move(pupil_left, 10, -5)
        c.move(pupil_right, -10, -5)
        c.eyes_crossed = True
    else:
        c.move(pupil_left, -10, 5)
        c.move(pupil_right, 10, 5)
        c.eyes_crossed = False

def cheeky(event):
    toggle_tongue()
    toggle_pupils()
    hide_happy(event)
    # Kumis bergerak saat nakal
    c.itemconfigure(whisker_left_middle, width=4)
    c.itemconfigure(whisker_right_middle, width=4)
    root.after(1000, toggle_tongue)
    root.after(1000, toggle_pupils)
    root.after(1000, lambda: c.itemconfigure(whisker_left_middle, width=2))
    root.after(1000, lambda: c.itemconfigure(whisker_right_middle, width=2))
    return

c.bind('<Double-1>', cheeky)

print("🐱 Pink Cat Screen Pet")
print("Kontrol:")
print("- Gerakkan mouse: Kucing bahagia")
print("- Double click: Kucing nakal")
print("- Keluar mouse: Normal")

root.mainloop()