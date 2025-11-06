#Parameters Integer
def add_numbers(num1, num2):
    result = num1 + num2
    return result
def add_numbers(num1, num2):
    result = num1 + num2
    return result
#------------ add code below -----------
sum_result = add_numbers(5, 3)
print(sum_result)

#Parameters String
def greet(name, time_of_day):
    greeting = "Good " + time_of_day + ", " + name + "!"
    return greeting
    return greeting
#-------------- Add code below --------------
name_value = "John"
time_of_day_value = "morning"
time_of_day_value = "morning"
#-------------- Add code below --------------
greeting_message = greet(name_value, time_of_day_value)
print(greeting_message)

#Parameters List
def calculate_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return average
    return average
#--------------- Add code below ---------------
scores = [85, 90, 78, 92, 88]
average_score = calculate_average(scores)
print(average_score)