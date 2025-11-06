fruits = ["Apple", "Mango", "Banana", "Orange"]
fruits.append("Grapes")
fruits.append("Melon")

print(fruits)

fruits.insert(2, "Pineapple") 
#------------- insert code above ----------
print(fruits)

fruits.remove("Apple")
fruits.remove("Orange")
#------------ add code above -------------
print(fruits)

exam_score = [75, 50, 80, 45, 65, 90, 100] # Nilai kelas diatas
print(exam_score)
exam_score.sort()
print("Score lowest to highest : ", exam_score)
remedial = exam_score[0:3]
passed = exam_score[3:]
print("Remedial score :" + str(remedial))
print("Passed score :" + str(passed))
