bola2=0
ade2=0
bimbo2=0
yemi2=0
details=['bola,ade,bimbo,yemi']
name=input('Enter your name: ')
if name in details:
    print(f'your name is {name}')
        if name=='bola':
            bola2=bola2+1

        elif name=='ade':
            ade2=ade2+1
        elif name=='bimbo':
            bimbo2=bimbo2+1
        else:
            yemi2=yemi2+1
else:
        print('sorry you are not registerd to use the studio')