def find_even_numbers():
    number_list = []
    count = int(input("Enter the number of values in the list: "))
    count = int(input("Enter the number of values in the list: "))
#------------------------ Add code below ------------------------
    for i in range(count):
        value = int(input("Enter value : "))
        number_list.append(value)
        number_list.append(value)
#--------------- Add code below ---------------
    even_numbers = []
    for number in number_list:
        if number % 2 == 0:
            even_numbers.append(number)
    return even_numbers
    return even_numbers
#--------------- Add code below ---------------
result = find_even_numbers()
print("Even numbers in the list:", result)