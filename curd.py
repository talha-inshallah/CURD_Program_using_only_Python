import os
from pathlib import Path


# For Viewing Files
def view_files():
    path = Path("")

    files_list = path.rglob("*")

    if not files_list:
        print("You have no File.")

    else:
        for i in files_list:

            if i.is_file() and i.exists() and i.suffix != ".py":
                print(i)


# For Creating new File
def create_file():

    view_files()

    name = input("File Name: ")

    p = Path(name)

    if p.is_file() and p.exists():
        print(f"File with name ({name} already Exist.)")

    elif not p.exists():

        with open(name, "w") as f:

            username = input("Enter Username: ")
            password = input("Enter Password: ")

            f.write(f"Username: {username} | Password: {password}\n")

        print(f"File ({name}) Created.")

    else:
        print("Something Wrong Occure.")


# For Updating File
def update_file():

    view_files()

    name = input("Which you want to Update: ")

    p = Path(name)

    if not p.exists():
        print(f"There is no Such File with Name ({name}).")

    elif p.is_file() and p.exists():

        choice = input(
            "\n1. For Rename This File\n2. For Append More Data in This File\n3. For OverWrites in This File\n4. For Stop Updating This File\n:| "
        )

        if choice.isdigit():
            choice = int(choice)

            if choice == 1:

                new_name = input("\nEnter New Name for This File: ")

                p.rename(new_name)

            elif choice == 2:

                with open(name, "a") as f:
                    username = input("Enter Username: ")
                    password = input("Enter Password: ")

                    f.write(f"Username: {username} | Password: {password}\n")
                print("Appended.")

            elif choice == 3:

                with open(name, "w") as f:
                    username = input("Enter Username: ")
                    password = input("Enter Password: ")

                    f.write(f"Username: {username} | Password: {password}\n")
                print("OverWrited.")

            else:
                print("Input Must Be Between 1 to 4.")

        else:
            print("Only Numbers Allow.")


# For Reading a File
def read_file():

    view_files()
    name = input("Which File You want to Read: ")

    p = Path(name)

    if not p.exists():

        print(f"There is no Such File with Name ({name}).")

    elif p.is_file() and p.exists():

        with open(name, "r") as f:
            data = f.read()
            print(data)

        print("File ({name}) Closed.")

    else:
        print("Something Wrong Ocure.")


# For Deleting File
def delete_file():

    view_files()
    name = input("Which File you want to Delete: ")

    p = Path(name)

    if not p.exists():
        print(f"There is File with Name ({name}).")

    elif p.is_file() and p.exists():
        os.remove(name)
        print(f"File ({name}) Deleted Successfully.")

    else:
        print("Something Wrong Occure.")


while True:

    choice = input(
        "1. For Viewing All Files\n2. For Creating New File\n3. For Updating File\n4. For Read a File\n5. For Deleting a File\n6. For Exit This Program\n:| "
    )

    if choice.isdigit():
        choice = int(choice)

        if choice == 1:
            view_files()

        elif choice == 2:
            create_file()

        elif choice == 3:
            update_file()

        elif choice == 4:
            read_file()

        elif choice == 5:
            delete_file()

        elif choice == 6:
            break

        else:
            print("Number Must be Between 1 to 6.")

    else:
        print("Only Numbers Allows.")
