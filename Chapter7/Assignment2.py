#Q1. Write a python program to input student name and marks of 3 subjects print name and percentage in output

name = input("Enter your name: ")
sub1 = input("Enter marks of sunject 1:")
sub2 = input("Enter marks of subject 2:")
sub3 = input("Enter marks of subject 3:")
# calaculating percentage 
percentage = ((int(sub1) + int(sub2) + int(sub3)) / 300) * 100
print(f" {name},your percentage is {percentage} %")


# Q2 Write a python program thats collects the multiple types data( name, age, height and student status ) from user input score them in a dictionary and then print out the collection of data ?
# create a dictionary ti store the data 
user_data = {}
# collect data frome the user 
user_data['name'] = input("Enter your name:")
user_data['age'] = int(input("Enter your age:"))
user_data['height'] = float(input("Enter your height in meters:"))
user_data['student status'] = bool(input("Enter your student staus (True/False):"))

print(user_data)



