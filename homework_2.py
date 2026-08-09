#homework_2

#Task1

def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            total = 0
            count = 0

            for line in file:
                name, salary = line.strip().split(",")
                total += int(salary)
                count += 1

            average = total / count

            return total, average

    except FileNotFoundError:
        return 0, 0


#Task2


def get_cats_info(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            cats = []

            for line in file:
                cat_id, name, age = line.strip().split(",")

                cat = {
                    "id": cat_id,
                    "name": name,
                    "age": age
                }

                cats.append(cat)

            return cats

    except FileNotFoundError:
        return []




#Task4


def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, args

def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    name, phone = args

    if name in contacts:
        contacts[name] = phone
        return "Contact updated."

    return "Contact not found."

def show_phone(args, contacts):
    name = args[0]

    if name in contacts:
        return contacts[name]

    return "Contact not found."

def show_all(contacts):
    if not contacts:
        return "No contacts found."

    result = ""

    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"

    return result.strip()

def main():
    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")

        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()


