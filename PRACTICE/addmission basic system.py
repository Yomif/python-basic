age = int(input("Enter the age: "))
if age < 18:
    print('sorry you are not eligible')
elif  age < 25 > 18:
    print('congrats you are eligible go to room 312 for your registering ')
elif age < 45 > 26:
    print('congrats you are eligible go to room 314 for your registering ')
else:
    print('we are sorry you are above eligible age ')

 # Calculate jamb score and determine eligbility for P UTME
Name = input('what is your name?: ')
print('welcome ', Name)
school = input('what school do you go?: ')
jamb_math = int(input('what is your jamb score for math?: '))
jamb_english = int(input('what is your jamb score for english?: '))
jamb_biology = int(input('what is your jamb score for biology?: '))
total = jamb_math + jamb_english + jamb_biology
if total > 200:
    print('congratulation', Name, 'you are eligible for POST UTME', 'Your total score  is:', total)
else:
     print('sorry! you are not eligible for POST UTME Your total score  is:', total)

