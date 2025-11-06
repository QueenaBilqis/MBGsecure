total = 100  #global variable 
def sum():
    x = 100
    y = 50
    total = x+y  #local variable
    print(total)
print(total)
sum()

def cough():
    print('cough')
   
def main():
    for i in range(3):
        cough()  # Call Function Cough
   
main()


def calculate_area(length, width):
    area = length * width
    print("The area is", area)

calculate_area(5, 3)