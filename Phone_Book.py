
phone_book = {
    '1111111111' : 'Amal',
    '2222222222' : 'Mohammed',
    '3333333333' : 'Khadijah',
    '4444444444' : 'Abdullah',
    '5555555555' : 'Rawan',
    '6666666666' : 'Faisal',
    '7777777777' : 'Layla',
}


def is_valid_number(number):
    count = 0
    for char in number:
        count += 1
    if count != 10:
        return False
    for char in number:
        if char < '0' or char > '9':
            return False
    return True
def find_name_by_number():
    phone_number = input("Enter the phone number: ")
    if is_valid_number(phone_number):
        for number in phone_book:
            if phone_number == number:
                print(phone_book[phone_number])
                return
        print("Sorry, the number is not found")
    else:
        print("This is invalid number")
def find_name_by_name():
    name = input('Enter your name: ')
    for number, owner in phone_book.items():
        if owner == name:
            print(number)
            return
    print("Sorry, the name is not found")

def add_new_contact():
    new_name = input('Enter the name: ')
    new_number = input('Enter the number: ')
    if new_name == '' or new_number == '':
        print("Sorry, the name and number cannot be empty")
        return
    elif is_valid_number(new_number):
        phone_book[new_number] = new_name
        print("Contact added successfully!")
    else:
        print("This is invalid number")

def remove_contact():
    remove_number = input('Enter the number: ')
    for number in phone_book.keys():
        if number == remove_number:
            phone_book.pop(number)
            print("Contact removed successfully!")
            return


def Menu():
    while True:
        choice = input("what do you want to do:\n"
                       "1.find_name_by_name\n"
                       "2.find_name_by_number\n"
                       "3.add_new_contact\n"
                       "4.remove_contact\n"
                       "5.end"
                       "Enter your choice number: ")
        if choice == '1':
            find_name_by_name()
        elif choice == '2':
            find_name_by_number()
        elif choice == '3':
            add_new_contact()
        elif choice == '4':
            remove_contact()
        elif choice == '5':
            return
        else:
            print("Sorry, the choice is not valid")


Menu()
