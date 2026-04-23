Account_balance = 300000
language = str(input("SELECT E for ENGLISH, N for OTHER LANGUAGES: ")).strip().upper()
if language == "E":
    pin = int(input("Enter the Card PIN:"))
    Amount = int(input("Enter the Amount you wish to withdral: "))
    Result = (Account_balance - Amount)
    if Amount > Account_balance:
        print('Transcation not sucessful insufficient balance')
    else:
        print('Transcation sucessful you new account balance is ', Result)

else:
    print(' SORRY! This system does not support other language')
