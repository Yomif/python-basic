subjects=['math','english','biology','chemistry']
grades=[]
for subject in subjects:
    grade= input( f'enter your grade in {subject}: ')
    grades.append(grade)
else:
    print('Thanks! your grade has been recorded.')
    print(grades)

    # question 1
    colours=['red','bule','green','yellow']
    print(colours[0])
    print(colours[1])
    print(colours[-1])
    print(colours[1:])
    print(colours[1:3])
    print(colours[3])

    # question 2
    Water_Level = [730, 709, 682, 712, 733, 751, 740]
    Water_Level[2] = 693
    print(Water_Level)

    # question 3
    Water_Level = [730, 709, 682, 712, 733, 751, 740]
    Water_Level.append(772)
    print(Water_Level)

    # question 4
    tourist_arrivals = [7.8, 9.0, 10.4, 14.7, 15.6, 22.7, 22.3, 14.8, 11.4, 8.6, 9.1]
    name = input("Enter your name: ")
    print('welcome', name)
    number = float(input("Enter your number:"))
    if number not in tourist_arrivals:
        print('value not found')
    else:
        print('value found')


#QUESTION 5&6
Monthly_spending = [2689.56, 2770.38, 2394.04, 2099.91, 3182.20, 3267.12, 1746.83, 2545.72, 3328.20, 3147.30,2462.61, 3890.45, 3000.00, 2000.00]
low = 0
medium = 0
high = 0
for amount in Monthly_spending:
    if amount < 2000:
                low += 1
    elif 2000 <= amount <= 3000:
                medium += 1
    else:
                high += 1
average_frist_half = sum(Monthly_spending[0:6]) / len(Monthly_spending[0:6])
average_second_half = sum(Monthly_spending[6:12]) / len(Monthly_spending[6:12])
print(f"martha's spending was low for {low} month,medium for {medium} month,high for {high} month ")
print( f"Average expense for jan-june is {average_frist_half}, Average expense for july-Dec is {average_second_half:}")


# question 7
spending_card1=[3231.22,3039.49,2813.55,2271.80,1922.53,2335.07]
spending_card2=[3883.04,3073.93,3727.18,2340.49,1651.91,1585.41,2025.85,3367.66,2442.75,2395.70,3328.55,3453.42]
total_spending=[]
for month in range(12):
    if month < len ( spending_card1):
        total=spending_card1+spending_card2
    else:
        total=spending_card1+spending_card2
print(f'{total}')




age = str(input ('Enter your age: '))
while age < "0", :
    age = str(input('Please enter a valid age (not "-"): '))
print(f'Your age is: {age}')




bola = 0
ade = 0
bimbo = 0
yemi = 0

details = ['bola', 'ade', 'bimbo', 'yemi']
name = input('Enter your name: ').strip().lower()  # Ensure case insensitivity

# Loop to count accesses until the user exceeds the limit
while True:
    if name in details:
        # Count the number of accesses for each user
        if name == 'bola':
            bola += 1
            if bola > 10:
                print("Access denied: You have exceeded the limit.")
                break
        elif name == 'ade':
            ade += 1
            if ade > 10:
                print("Access denied: You have exceeded the limit.")
                break
        elif name == 'bimbo':
            bimbo += 1
            if bimbo > 10:
                print("Access denied: You have exceeded the limit.")
                break
        elif name == 'yemi':
            yemi += 1
            if yemi > 10:
                print("Access denied: You have exceeded the limit.")
                break

        # If under limit, allow access
        print(f"Welcome {name}! You have accessed the studio {eval(name)} times.")

        # Ask for next access attempt or exit
        next_access = input("Do you want to access again? (yes/no): ").strip().lower()
        if next_access != 'yes':
            break

    else:
        print('Sorry, you are not registered to use the studio.')
        break
