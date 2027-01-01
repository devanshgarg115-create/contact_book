import json

FILE = "contacts.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save(contacts):
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=2)

contacts = load()

while True:
    print("\n1.Add 2.View 3.Search 4.Delete 5.Exit 6.Edit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ").strip()
        phone = input("Phone: ").strip()
        if not name or not phone:
            print("Name and phone are required.")
        elif name in contacts:
            print("Contact already exists.")
        else:
            contacts[name] = phone
            save(contacts)
            print("Added.")
    elif choice == "2":
        if not contacts:
            print("No contacts yet.")
        for name, phone in contacts.items():
            print(name, "-", phone)
    elif choice == "3":
        name = input("Name: ").strip()
        print(contacts.get(name, "Not found."))
    elif choice == "4":
        name = input("Name: ").strip()
        if name in contacts:
            del contacts[name]
            save(contacts)
            print("Deleted.")
        else:
            print("Not found.")
    elif choice == "5":
        break
    elif choice == "6":
        name = input("Name: ").strip()
        if name in contacts:
            phone = input("New phone: ").strip()
            if phone:
                contacts[name] = phone
                save(contacts)
                print("Updated.")
            else:
                print("Phone is required.")
        else:
            print("Not found.")
    else:
        print("Invalid choice.")
        