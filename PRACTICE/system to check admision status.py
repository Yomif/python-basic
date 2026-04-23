#To check the name of a student if he was admitted
students=['ade','tolu','kemi','bola','caleb','jousha','sam','john','bolu','temi','jomiloju ']
check= input('Enter your name ')
if check in students:
    print('congratulation You are Admitted')
else:students.append(check)
print(students)
print('congratulation' , check , )