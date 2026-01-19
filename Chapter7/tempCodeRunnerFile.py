user_data = {}
# collect data frome the user 
user_data['name'] = input("Enter your name:")
user_data['age'] = int(input("Enter your age:"))
user_data['height'] = float(input("Enter your height in meters:"))
user_data['student status'] = bool(input("Enter your student staus (True/False):"))

print(user_data)