def calculate_average():
    scores = [70, 85, 90, 65, 80]  # List of scores
    total = 0  # Variable to store the sum of scores
    total = 0
#--------------- add code below ----------------
    for score in scores:
        total += score  # Add each score to the total
   
    average = total / len(scores)  # Calculate the average score
   
    if average >= 70:
        status = "Pass"
    else:
        status = "Fail"
    print("Average score: ", average)
    print("Pass status: ", status)
    print("Pass status: ", status)
#------------- add code below --------------
print("Exam Score Average Calculator")
calculate_average()