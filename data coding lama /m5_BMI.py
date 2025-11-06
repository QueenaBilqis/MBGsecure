while True:
    print("Body Mass Index (BMI) Calculator")
    print("-" * 35)
    
    try:
        weight = float(input("How much do you weigh in kilograms? "))
        height = float(input("How tall are you in meters? "))
        
        # Input validation
        if weight <= 0 or height <= 0:
            print("Please enter positive values for weight and height.")
            continue
            
        # Calculate BMI
        bmi = weight / (height * height)
        
        # Determine BMI category
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi <= 24.9:
            category = "Normal Weight"
        elif 25.0 <= bmi <= 29.9:
            category = "Overweight"
        else:
            category = "Obesity"
        
        # Display results
        print(f"\nYour BMI = {bmi:.2f}")
        print(f"Category: {category}")
        print()
        
    except ValueError:
        print("Please enter valid numbers for weight and height.")
        continue
    
    # Ask if user wants to continue
    ans = input("Do you want to calculate again? (y/n): ").lower().strip()
    if ans == "n" or ans == "no":
        break
    
print("Thank you for using the BMI calculator!")
