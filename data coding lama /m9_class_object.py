class Fruits:
    def __init__(self, name, shape, color, taste, stock):
        self.name = name
        self.shape = shape
        self.color = color
        self.taste = taste
        self.stock = stock
    
    def describe(self):
        print(f"Fruit: {self.name}")
        print(f"Shape: {self.shape}")
        print(f"Color: {self.color}")
        print(f"Taste: {self.taste}")
        print(f"Stock: {self.stock}")
        print(f"We can make salad, juice, and pudding with {self.name}")

# Create fruit objects
fruits_1 = Fruits("Apple", "Round", "Red", "Sweet", 10)
fruits_2 = Fruits("Banana", "Curved", "Yellow", "Sweet", 20)
fruits_3 = Fruits("Orange", "Round", "Orange", "Sweet and Sour", 15)

# Display information about each fruit
print("=== APPLE ===")
print(f"Object: {fruits_1}")
print(f"Name: {fruits_1.name}")
fruits_1.describe()

print("\n=== BANANA ===")
print(f"Object: {fruits_2}")
print(f"Name: {fruits_2.name}")
fruits_2.describe()

print("\n=== ORANGE ===")
print(f"Object: {fruits_3}")
print(f"Name: {fruits_3.name}")
fruits_3.describe()

# You can also print the class itself
print(f"\nClass: {Fruits}")
class Fruits:
    def __init__(self, name, shape, color, taste, stock):
        self.name = name
        self.shape = shape
        self.color = color
        self.taste = taste
        self.stock = stock
    
    def describe(self):
        print(f"=== {self.name} Description ===")
        print(f"Shape: {self.shape}")
        print(f"Color: {self.color}")
        print(f"Taste: {self.taste}")
        print(f"Stock: {self.stock}")
        print()
    
    def make_salad(self):
        print(f"=== {self.name} Stock ===")
        print(f"Remaining stock before making salad is {self.stock} fruits")
        print("Fruit used to make salad : 2 fruits")
        self.stock -= 2
        print(f"Remaining fruit stock now is {self.stock} fruit")
        print()

# Create fruit instances (assuming fruits_1 and fruits_2 exist)
# You'll need to create these with appropriate values
fruits_1 = Fruits("Apple", "Round", "Red", "Sweet", 10)
fruits_2 = Fruits("Banana", "Curved", "Yellow", "Sweet", 12)
fruits_3 = Fruits("Orange", "Round", "Orange", "Sweet and Sour", 15)

# Test the describe method
fruits_1.describe()
fruits_2.describe()
fruits_3.describe()

# Test the make_salad method
fruits_1.make_salad()
fruits_1.make_salad()