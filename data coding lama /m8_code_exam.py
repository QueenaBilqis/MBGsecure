#### QUESTION 1####
#Empty bucket
bucket = []

bucket.append("Apple")
bucket.append("Banana")
bucket.append("Milk")
bucket.append("Bread")
bucket.append("Eggs")

#Show items inside bucket
print(bucket)


def calculate_triangle_area(base, height):
    """Calculate the area of the triangle using the base and height"""
    area = (base * height) / 2
    return area

def main():
    """Main function to run the triangle area calculation program"""
    # Print program header
    print("Triangle Area Calculation Program")
    print("-" * 35)
    
    try:
        # Prompt the user to enter the base and height of the triangle
        base = float(input("Enter the length of the base: "))
        height = float(input("Enter the height: "))
        
        # Input validation
        if base <= 0 or height <= 0:
            print("Please enter positive values for base and height.")
            return
        
        # Call the calculate_triangle_area() function to calculate the area
        area = calculate_triangle_area(base, height)
        
        # Print the result
        print(f"The area of the triangle is {area:.2f} square units")
        
    except ValueError:
        print("Please enter valid numbers for base and height.")

# Call the main function
if __name__ == "__main__":
    main()