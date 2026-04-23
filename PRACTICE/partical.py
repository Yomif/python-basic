# check_admission_status()def check_admission_status():
existing_names = ["Alice", "Bob", "Charlie", "tolu" ,"jomi" ,"caleb", "kola","femi"]
name = input("Enter your first name: ")
if name not in existing_names:
    existing_names.append(name)
    print("Welcome " + name + " You have been added to the list.")
else:
    print("Welcome back "+ name)
school_name = input("Enter your secondary school name: ")
age = int(input('Enter your age:'))
if age < 18:
        print('Sorry! Admission Denied because of age limit.')
elif  25 > age > 18:
    print('congrats you are eligible go to room 312 for your registering ')
elif  60 >age >26:
    print('congrats you are eligible go to room 314 for your registering ')
    level_results = input("Enter your O-Level results...comma-separated, e.g., credit, pass, fail: ")

else: print('Sorry! Admission Denied because of age limit. ')








