import main

def addUser():
    first_name = input('Enter your First Name: ')
    last_name = input('Enter your Last Name: ')
    email = input('Enter your Email: ')
    main.addRecord(first_name,last_name, email)
    
def addUsers():
    details = []
    count = 0
    while count<=3:
        first_name = input('Enter your First Name: ')
        last_name = input('Enter your Last Name: ')
        email = input('Enter your Email: ')
        details.append((first_name,last_name,email))
        count += 1
    main.addRecords(details)
    print(details)
    print('------------------------------------------------------------')
    
def email():
    email = input("Enter the searching email : ")
    main.emailLookup(email)
    

email()    
#addUsers()    
#main.showAll()