# My MINI CONTACT BOOK APP

# First I create an empty dictionary to store my contact numbers and names (data)

contacts = {}


# Design output logic with options for the user.

print("==" * 20)
print("\t__WELCOME TO THE PHONEBOOK__")
print("==" * 20)


# Input options for the user.

print("\nPick an option")
print("\n1. add Contact")
print("2. Search contact")
print("3. Delete contact")
print("4. Exit")

# Functions to handle complex tasks.

def add_contact():
    name = input("Enter name to add: ").title().strip()
    number = int(input("Enter number to add: "))
    contacts[name] = number
    print("Contact added successfully\n")
    print(contacts)
    #return contacts
    
  
def search_contact():
    name = input("Enter name to search: ").title().strip()
    if name in contacts:
        print(f"{name}\t{contacts[name]}")
    else:
        print("Contact not found\n")
        print(contacts)
        

def delete_contact():
    name = input("Enter name to search: ").strip()
    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully")
    else:
        print("\nContact not found")
        print(contacts)
        
    
# declare a while loop to control input choice logic.

while True:
    option = int(input("Enter your option: "))
    if option == 1:
        add_contact()
    elif option == 2:
        search_contact()
    elif option == 3:
        delete_contact()
    elif option == 4:
        print("\nThank you for using my contact book app")
        break
    else:
        print("Invalid option. Please choose 1 to 4")