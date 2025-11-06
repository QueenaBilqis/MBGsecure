import tkinter as tk
from tkinter import messagebox
import random
import math
import time

class ScreenPetDog:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("My Pet Dog 🐕")
        self.root.geometry("800x600")
        self.root.configure(bg='lightblue')
        
        # Pet stats
        self.happiness = 100
        self.energy = 100
        self.hunger = 50
        self.health = 100
        
        # Pet state
        self.is_sleeping = False
        self.is_playing = False
        self.pet_x = 400
        self.pet_y = 300
        self.direction_x = random.choice([-1, 1])
        self.direction_y = random.choice([-1, 1])
        
        self.setup_ui()
        self.create_pet()
        self.start_pet_loop()
        
    def setup_ui(self):
        # Title
        title_label = tk.Label(self.root, text="🐕 My Virtual Dog Pet 🐕", 
                              font=("Arial", 20, "bold"), 
                              bg='lightblue', fg='darkblue')
        title_label.pack(pady=10)
        
        # Stats frame
        stats_frame = tk.Frame(self.root, bg='lightblue')
        stats_frame.pack(pady=5)
        
        # Create stat displays
        self.happiness_label = tk.Label(stats_frame, text=f"😊 Happiness: {self.happiness}%", 
                                       font=("Arial", 12), bg='lightblue')
        self.happiness_label.grid(row=0, column=0, padx=10)
        
        self.energy_label = tk.Label(stats_frame, text=f"⚡ Energy: {self.energy}%", 
                                    font=("Arial", 12), bg='lightblue')
        self.energy_label.grid(row=0, column=1, padx=10)
        
        self.hunger_label = tk.Label(stats_frame, text=f"🍖 Hunger: {self.hunger}%", 
                                    font=("Arial", 12), bg='lightblue')
        self.hunger_label.grid(row=0, column=2, padx=10)
        
        self.health_label = tk.Label(stats_frame, text=f"❤️ Health: {self.health}%", 
                                    font=("Arial", 12), bg='lightblue')
        self.health_label.grid(row=0, column=3, padx=10)
        
        # Canvas for pet
        self.canvas = tk.Canvas(self.root, width=700, height=400, bg='lightgreen')
        self.canvas.pack(pady=10)
        
        # Control buttons
        control_frame = tk.Frame(self.root, bg='lightblue')
        control_frame.pack(pady=10)
        
        tk.Button(control_frame, text="🍖 Feed", command=self.feed_pet,
                 font=("Arial", 12), bg='orange', fg='white').grid(row=0, column=0, padx=5)
        
        tk.Button(control_frame, text="🎾 Play", command=self.play_with_pet,
                 font=("Arial", 12), bg='green', fg='white').grid(row=0, column=1, padx=5)
        
        tk.Button(control_frame, text="😴 Sleep", command=self.put_to_sleep,
                 font=("Arial", 12), bg='purple', fg='white').grid(row=0, column=2, padx=5)
        
        tk.Button(control_frame, text="💊 Heal", command=self.heal_pet,
                 font=("Arial", 12), bg='red', fg='white').grid(row=0, column=3, padx=5)
        
        tk.Button(control_frame, text="🎨 Change Color", command=self.change_color,
                 font=("Arial", 12), bg='pink', fg='white').grid(row=0, column=4, padx=5)
    
    def create_pet(self):
        self.pet_color = 'brown'
        # Draw dog body
        self.dog_body = self.canvas.create_oval(self.pet_x-30, self.pet_y-20, 
                                               self.pet_x+30, self.pet_y+20, 
                                               fill=self.pet_color, outline='black', width=2)
        
        # Draw dog head
        self.dog_head = self.canvas.create_oval(self.pet_x-20, self.pet_y-40, 
                                               self.pet_x+20, self.pet_y-10, 
                                               fill=self.pet_color, outline='black', width=2)
        
        # Draw ears
        self.dog_ear1 = self.canvas.create_oval(self.pet_x-25, self.pet_y-35, 
                                               self.pet_x-15, self.pet_y-25, 
                                               fill='darkbrown', outline='black')
        self.dog_ear2 = self.canvas.create_oval(self.pet_x+15, self.pet_y-35, 
                                               self.pet_x+25, self.pet_y-25, 
                                               fill='darkbrown', outline='black')
        
        # Draw eyes
        self.dog_eye1 = self.canvas.create_oval(self.pet_x-10, self.pet_y-30, 
                                               self.pet_x-5, self.pet_y-25, 
                                               fill='black')
        self.dog_eye2 = self.canvas.create_oval(self.pet_x+5, self.pet_y-30, 
                                               self.pet_x+10, self.pet_y-25, 
                                               fill='black')
        
        # Draw nose
        self.dog_nose = self.canvas.create_oval(self.pet_x-3, self.pet_y-20, 
                                               self.pet_x+3, self.pet_y-15, 
                                               fill='black')
        
        # Draw tail
        self.dog_tail = self.canvas.create_oval(self.pet_x+25, self.pet_y-5, 
                                               self.pet_x+35, self.pet_y+5, 
                                               fill=self.pet_color, outline='black')
        
        # Draw legs
        self.dog_leg1 = self.canvas.create_rectangle(self.pet_x-20, self.pet_y+15, 
                                                    self.pet_x-15, self.pet_y+25, 
                                                    fill=self.pet_color, outline='black')
        self.dog_leg2 = self.canvas.create_rectangle(self.pet_x-5, self.pet_y+15, 
                                                    self.pet_x, self.pet_y+25, 
                                                    fill=self.pet_color, outline='black')
        self.dog_leg3 = self.canvas.create_rectangle(self.pet_x+5, self.pet_y+15, 
                                                    self.pet_x+10, self.pet_y+25, 
                                                    fill=self.pet_color, outline='black')
        self.dog_leg4 = self.canvas.create_rectangle(self.pet_x+15, self.pet_y+15, 
                                                    self.pet_x+20, self.pet_y+25, 
                                                    fill=self.pet_color, outline='black')
        
        # Bind click event
        self.canvas.bind("<Button-1>", self.pet_clicked)
    
    def move_pet_parts(self, dx, dy):
        """Move all pet parts together"""
        parts = [self.dog_body, self.dog_head, self.dog_ear1, self.dog_ear2,
                self.dog_eye1, self.dog_eye2, self.dog_nose, self.dog_tail,
                self.dog_leg1, self.dog_leg2, self.dog_leg3, self.dog_leg4]
        
        for part in parts:
            self.canvas.move(part, dx, dy)
    
    def pet_clicked(self, event):
        """Handle pet clicking"""
        self.happiness = min(100, self.happiness + 10)
        self.show_message("Woof! 🐕 *tail wagging*")
        self.update_stats()
        
        # Make pet jump
        self.canvas.create_text(event.x, event.y-30, text="❤️", font=("Arial", 16), 
                               fill='red', tags="temp")
        self.root.after(1000, lambda: self.canvas.delete("temp"))
    
    def feed_pet(self):
        if self.hunger > 10:
            self.hunger = max(0, self.hunger - 30)
            self.health = min(100, self.health + 10)
            self.happiness = min(100, self.happiness + 15)
            self.show_message("Yum yum! 🍖 *happy munching sounds*")
        else:
            self.show_message("I'm too full! 😋")
        self.update_stats()
    
    def play_with_pet(self):
        if self.energy > 20:
            self.energy = max(0, self.energy - 20)
            self.happiness = min(100, self.happiness + 25)
            self.hunger = min(100, self.hunger + 15)
            self.is_playing = True
            self.show_message("Let's play! 🎾 *excited barking*")
            self.play_animation()
        else:
            self.show_message("I'm too tired to play... 😴")
        self.update_stats()
    
    def play_animation(self):
        """Animate pet playing"""
        for i in range(10):
            dx = random.randint(-10, 10)
            dy = random.randint(-10, 10)
            self.root.after(i*100, lambda dx=dx, dy=dy: self.move_pet_parts(dx, dy))
        
        self.root.after(1000, lambda: setattr(self, 'is_playing', False))
    
    def put_to_sleep(self):
        self.is_sleeping = not self.is_sleeping
        if self.is_sleeping:
            self.show_message("Zzz... 😴 *peaceful snoring*")
            # Draw sleep effects
            self.canvas.create_text(self.pet_x+40, self.pet_y-50, text="💤", 
                                   font=("Arial", 20), tags="sleep")
        else:
            self.show_message("*yawn* Good morning! 😊")
            self.canvas.delete("sleep")
        self.update_stats()
    
    def heal_pet(self):
        if self.health < 100:
            self.health = min(100, self.health + 30)
            self.happiness = min(100, self.happiness + 10)
            self.show_message("Feeling much better! ❤️ *happy bark*")
        else:
            self.show_message("I'm already healthy! 💪")
        self.update_stats()
    
    def change_color(self):
        colors = ['brown', 'pink', 'golden', 'black', 'white', 'gray', 'orange']
        new_color = random.choice([c for c in colors if c != self.pet_color])
        self.pet_color = new_color
        
        # Update pet color
        parts_to_color = [self.dog_body, self.dog_head, self.dog_tail, 
                         self.dog_leg1, self.dog_leg2, self.dog_leg3, self.dog_leg4]
        for part in parts_to_color:
            self.canvas.itemconfig(part, fill=new_color)
        
        self.show_message(f"Wow! I'm {new_color} now! ✨")
    
    def update_stats(self):
        """Update stat displays"""
        self.happiness_label.config(text=f"😊 Happiness: {self.happiness}%")
        self.energy_label.config(text=f"⚡ Energy: {self.energy}%")
        self.hunger_label.config(text=f"🍖 Hunger: {self.hunger}%")
        self.health_label.config(text=f"❤️ Health: {self.health}%")
    
    def show_message(self, message):
        """Show message from pet"""
        self.canvas.create_text(self.pet_x, self.pet_y-60, text=message, 
                               font=("Arial", 10), fill='blue', tags="message")
        self.root.after(3000, lambda: self.canvas.delete("message"))
    
    def pet_ai_behavior(self):
        """Automatic pet behavior"""
        # Decrease stats over time
        if not self.is_sleeping:
            self.hunger = min(100, self.hunger + 1)
            self.energy = max(0, self.energy - 0.5)
            
            if self.hunger > 80:
                self.health = max(0, self.health - 1)
                self.happiness = max(0, self.happiness - 2)
        else:
            # Sleeping restores energy
            self.energy = min(100, self.energy + 2)
        
        # Random movement
        if not self.is_sleeping and not self.is_playing:
            if random.random() < 0.1:  # 10% chance to move
                dx = random.randint(-20, 20)
                dy = random.randint(-20, 20)
                
                new_x = self.pet_x + dx
                new_y = self.pet_y + dy
                
                # Keep pet within canvas bounds
                if 50 < new_x < 650 and 50 < new_y < 350:
                    self.move_pet_parts(dx, dy)
                    self.pet_x = new_x
                    self.pet_y = new_y
        
        # Random messages
        if random.random() < 0.005:  # Very rare random messages
            messages = ["Woof!", "I love you! ❤️", "*sniff sniff*", "Pet me! 🐕", 
                       "*tail wagging*", "Where's my treat? 🍖"]
            self.show_message(random.choice(messages))
        
        self.update_stats()
    
    def start_pet_loop(self):
        """Main pet loop"""
        self.pet_ai_behavior()
        self.root.after(1000, self.start_pet_loop)  # Update every second
    
    def run(self):
        """Start the pet application"""
        self.root.mainloop()

# Create and run the pet
if __name__ == "__main__":
    pet = ScreenPetDog()
    pet.run()