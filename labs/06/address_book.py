def format_contact(contact):
    name = contact["name"]
    phone = contact["phone"]
    email = contact["email"]
    address = contact["address"]
    month_of_birth = contact["month_of_birth"]
    hometown = contact["hometown"]
    age = contact["age"]
    notes = contact["notes"]
    return f"{name}\nPhone: {phone}\nEmail: {email}\nAddress: {address}\nMonth of birth: {month_of_birth}\nHometown: {hometown}\nAge: {age}\nNotes: {notes}"

def menu():
    print("Options:\n[1] View all contacts\n[2] Add new contact\n[3] View a single contact\n[4] Remove a contact\n[5] Update a contact\n[6] Exit")

def num_input(prompt):
    while True:
        user = input(prompt)
        if user.isdigit():
            return int(user)
        print("Invalid input, try again!")


def add_contact(contacts, name, phone, email, address, month_of_birth, hometown, age, notes):
    contacts[name] = {}
    contacts[name]["phone"] = phone
    contacts[name]["name"] = name
    contacts[name]["email"] = email
    contacts[name]["address"] = address
    contacts[name]["month_of_birth"] = month_of_birth
    contacts[name]["hometown"] = hometown
    contacts[name]["age"] = age
    contacts[name]["notes"] = notes
    

def view_contact(contacts, name):
    if name in contacts:
        print(format_contact(contacts[name]))
    else:
        print("Invalid contact")
        

def remove_contact(contacts, name):
    if name in contacts:
        contacts.pop(name)
        print("Removed contact",name)
    else:
        print("Invalid contact")

def update_contact(contacts, name, value_name, new_value):
    if name in contacts:
        if value_name in contacts[name]:
            contacts[name][value_name] = new_value
            print("updated contact")
        else:
            print("Invalid contact") 

def list_contacts(contacts):
    for key in contacts.keys():
        print("-", key)


def main():
    contacts = {}
    while True:
        menu()
        choice = num_input(">> ")
        if choice == 1:
                list_contacts(contacts)
        elif choice == 2:
            name = input("Enter a name: ")
            phone = input("Enter a phone number: ")
            email = input("Enter an email address: ")
            address = input("Enter an address: ")
            month_of_birth = input("Enter month of birth: ")
            hometown = input("Enter hometown: ")
            age = input("Enter age: ")
            notes = input("Enter a note: ")
            add_contact(contacts, name, phone, email, address, month_of_birth, hometown, age, notes)
            print("Added contact", name)
        elif choice == 3:
            name = input("Enter the name of the user to view: ")
            view_contact(contacts, name) 
        elif choice == 4:
                name = input("Enter the name of the user to remove: ")
                remove_contact(contacts, name)
        elif choice == 5:
                name = input("Enter the name of the user to update: ")
                value_name = input("Enter the field to update: ")
                new_value = input("Enter the new value to store: ")
                update_contact(contacts, name, value_name, new_value)
        elif choice == 6:
            print("Exiting the program")
            return 
                
                
    

if __name__ == "__main__":
    main()
