import json
import os

CONTACTS_FILE = 'contacts.json'

# Load contacts from the JSON file
def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, 'r') as f:
            return json.load(f)
    return []

# Save contacts to the JSON file
def save_contacts(contacts):
    with open(CONTACTS_FILE, 'w') as f:
        json.dump(contacts, f, indent=4)

# Add a new contact
def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })
    print("Contact added successfully.")

# View all contacts in a list
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    print("\nContact List:")
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} - {c['phone']}")

# Search for a contact by name or phone
def search_contact(contacts):
    keyword = input("Search by name or phone: ")
    results = [c for c in contacts if keyword.lower() in c['name'].lower() or keyword in c['phone']]
    if results:
        print(f"\n Found {len(results)} contact(s):")
        for c in results:
            print(f"\nName: {c['name']}\nPhone: {c['phone']}\nEmail: {c['email']}\nAddress: {c['address']}")
    else:
        print("No matching contact found.")

# Update an existing contact by name
def update_contact(contacts):
    name = input("Enter the name of the contact to update: ")
    for c in contacts:
        if c["name"].lower() == name.lower():
            c["phone"] = input("Enter new phone: ")
            c["email"] = input("Enter new email: ")
            c["address"] = input("Enter new address: ")
            print("Contact updated successfully.")
            return
    print("Contact not found.")

# Delete a contact by name
def delete_contact(contacts):
    name = input("Enter the name of the contact to delete: ")
    for c in contacts:
        if c["name"].lower() == name.lower():
            contacts.remove(c)
            print("Contact deleted successfully.")
            return
    print("Contact not found.")

# Main menu loop
def main():
    contacts = load_contacts()
    
    while True:
        print("\n====== Contact Book Menu ======")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("==================================")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            save_contacts(contacts)
            print("Contacts saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
