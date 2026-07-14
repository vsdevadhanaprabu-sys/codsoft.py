contacts = []
def add_contact():
    print("\n------ Add New Contact ------")
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")
    contact = {
        "Name": name,
        "Phone": phone,
        "Email": email,
        "Address": address
    }
    contacts.append(contact)
    print("\nContact added successfully!\n")
def view_contacts():
    if len(contacts) == 0:
        print("\nNo contacts found.\n")
        return
    print("\n------------ CONTACT LIST ------------")
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['Name']} - {contact['Phone']}")
    print()
def search_contact():
    if len(contacts) == 0:
        print("\nNo contacts available.\n")
        return
    search = input("Enter Name or Phone Number: ").lower()
    found = False
    for contact in contacts:
        if search == contact["Name"].lower() or search == contact["Phone"]:
            print("\n------ Contact Found ------")
            print("Name    :", contact["Name"])
            print("Phone   :", contact["Phone"])
            print("Email   :", contact["Email"])
            print("Address :", contact["Address"])
            found = True
    if not found:
        print("\nContact not found.\n")
def update_contact():
    if len(contacts) == 0:
        print("\nNo contacts available.\n")
        return
    phone = input("Enter Phone Number of Contact to Update: ")
    for contact in contacts:
        if contact["Phone"] == phone:
            print("\nEnter New Details")
            contact["Name"] = input("New Name: ")
            contact["Phone"] = input("New Phone Number: ")
            contact["Email"] = input("New Email: ")
            contact["Address"] = input("New Address: ")
            print("\nContact updated successfully!\n")
            return
    print("\nContact not found.\n")
def delete_contact():
    if len(contacts) == 0:
        print("\nNo contacts available.\n")
        return
    phone = input("Enter Phone Number to Delete: ")
    for contact in contacts:
        if contact["Phone"] == phone:
            contacts.remove(contact)
            print("\nContact deleted successfully!\n")
            return
    print("\nContact not found.\n")
while True:
    print("======================================")
    print("          CONTACT BOOK")
    print("======================================")
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    choice = input("\nEnter your choice (1-6): ")
    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        update_contact()
    elif choice == '5':
        delete_contact()
    elif choice == '6':
        print("\nThank you for using Contact Book!")
        break
    else:
        print("\nInvalid Choice! Please try again.\n")