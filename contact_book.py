
import json
import os

FILE = "contacts.json"

def load_contacts():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)
    return []

def save_contacts(contacts):
    with open(FILE, "w") as file:
        json.dump(contacts, file, indent=4)

contacts = load_contacts()

while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")

        contacts.append({"name": name, "phone": phone})
        save_contacts(contacts)
        print("Contact saved!")

    elif choice == "2":
        for contact in contacts:
            print(contact["name"], contact["phone"])

    elif choice == "3":
        search = input("Enter name to search: ")
        for contact in contacts:
            if contact["name"].lower() == search.lower():
                print(contact)
                break
        else:
            print("Contact not found")

    elif choice == "4":
        break

    else:
        print("Invalid choice")