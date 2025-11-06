score = int(input("Enter the exam score: "))
if score > 90 :
    print ("The Score Predicate is A" )
elif score < 90 :
    print("The Score Predicate is B")
elif score < 80 :
    print("The Score Predicate is C")
elif score < 70 : 
    print("The Score Predicate is D")
else:
    print("The Score Predicate is E")

day = input("Enter the day name: ").lower()
if day == "monday" or day == "tuesday" or day == "wednesday" or day == "thursday" or day == "friday":
    print("The day is a weekday.")
elif day == "saturday" or day == "sunday":
    print("The day is a weekend.")
else:
    print("Invalid day name entered.")