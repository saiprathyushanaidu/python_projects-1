# Contact Book Application with Delete & Update

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    
    with open("contacts.txt", "a") as file:
        file.write(f"{name},{phone},{email}\n")
    print("✅ Contact added successfully!\n")


def view_contacts():
    try:
        with open("contacts.txt", "r") as file:
            contacts = file.readlines()
            if not contacts:
                print("No contacts found.\n")
            else:
                print("\n--- Contact List ---")
                for contact in contacts:
                    name, phone, email = contact.strip().split(",")
                    print(f"Name: {name}, Phone: {phone}, Email: {email}")
                print()
    except FileNotFoundError:
        print("No contacts file found. Add a contact first!\n")


def search_contact():
    search_name = input("Enter name to search: ")
    found = False
    try:
        with open("contacts.txt", "r") as file:
            for contact in file:
                name, phone, email = contact.strip().split(",")
                if name.lower() == search_name.lower():
                    print(f"\nFound Contact → Name: {name}, Phone: {phone}, Email: {email}\n")
                    found = True
                    break
        if not found:
            print("Contact not found.\n")
    except FileNotFoundError:
        print("No contacts file found. Add a contact first!\n")


def delete_contact():
    delete_name = input("Enter name to delete: ")
    try:
        with open("contacts.txt", "r") as file:
            contacts = file.readlines()
        
        with open("contacts.txt", "w") as file:
            deleted = False
            for contact in contacts:
                name, phone, email = contact.strip().split(",")
                if name.lower() != delete_name.lower():
                    file.write(contact)
                else:
                    deleted = True
            if deleted:
                print("🗑️ Contact deleted successfully!\n")
            else:
                print("Contact not found.\n")
    except FileNotFoundError:
        print("No contacts file found. Add a contact first!\n")


def update_contact():
    update_name = input("Enter name to update: ")
    try:
        with open("contacts.txt", "r") as file:
            contacts = file.readlines()
        
        with open("contacts.txt", "w") as file:
            updated = False
            for contact in contacts:
                name, phone, email = contact.strip().split(",")
                if name.lower() == update_name.lower():
                    print("Enter new details:")
                    new_phone = input("New Phone Number: ")
                    new_email = input("New Email: ")
                    file.write(f"{name},{new_phone},{new_email}\n")
                    updated = True
                else:
                    file.write(contact)
            if updated:
                print("✏️ Contact updated successfully!\n")
            else:
                print("Contact not found.\n")
    except FileNotFoundError:
        print("No contacts file found. Add a contact first!\n")


def main():
    while True:
        print("📒 Contact Book Menu")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Update Contact")
        print("6. Exit")
        
        choice = input("Choose an option (1-6): ")
        
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            update_contact()
        elif choice == "6":
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
