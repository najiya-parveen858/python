# print("file handling--------------------")
# # fp=open("MyFile.txt")
# fp=open("MyFile.txt","r")
# print(fp)
# # print(fp.read())
# # print(fp.readlines())
# print(fp.readline())
# print(fp.readline())
# fp=open("MyFile.txt","w")
# # fp.write("new content by write mode")
# # fp=open("MyFile2.txt","w")
# # fp.write("new content by write mode")
# fp.writelines(["Lines1\n","lines2\n","lines3\n"])

# data=["line1","lines2","lines3"]
# for i in data:
#     fp.write(i+"\n")

# fp=open("MyFile.txt","a")
# fp.write("new line using append mode")
# fp.writelines(["lines4","lines5","lines6"])
# open("NewFileByX.txt","x")

# fp=open("MyFile.txt","w+")
# fp.write("line2")
# fp.seek(0)
# print(fp.read())

# fp=open("MyFile.txt","r")
# print(fp.read())

#create a phonebook management  prgrm using list and dictionary , it should handle CRUD operations
#c=create,R=retrieve,U=update,D=delete

# phonebook={"jasim":{"name":"jasim","phone":9876543210},"anu":{"name":"anu","phone":8765432190}}



phonebook = {
    "jasim": {"name": "jasim", "phone": 9876543210},
    "anu": {"name": "anu", "phone": 8765432190}
}

# Phonebook Management Program using Dictionary

phonebook = {
    "jasim": {"name": "jasim", "phone": 9876543210},
    "anu": {"name": "anu", "phone": 8765432190}
}

# while True:
#     print("\n----- PHONEBOOK MENU -----")
#     print("1. Create Contact")
#     print("2. Retrieve Contact")
#     print("3. Update Contact")
#     print("4. Delete Contact")
#     print("5. Display All Contacts")
#     print("6. Exit")

#     choice = input("Enter your choice (1-6): ")

#     # CREATE
#     if choice == "1":
#         name = input("Enter name: ")
#         phone = input("Enter phone number: ")

#         if name in phonebook:
#             print("Contact already exists!")
#         else:
#             phonebook[name] = {"name": name, "phone": phone}
#             print("Contact added successfully!")

#     # RETRIEVE
#     elif choice == "2":
#         name = input("Enter name to search: ")

#         if name in phonebook:
#             print("Contact Found:")
#             print("Name:", phonebook[name]["name"])
#             print("Phone:", phonebook[name]["phone"])
#         else:
#             print("Contact not found!")

#     # UPDATE
#     elif choice == "3":
#         name = input("Enter name to update: ")

#         if name in phonebook:
#             new_phone = input("Enter new phone number: ")
#             phonebook[name]["phone"] = new_phone
#             print("Contact updated successfully!")
#         else:
#             print("Contact not found!")

#     # DELETE
#     elif choice == "4":
#         name = input("Enter name to delete: ")

#         if name in phonebook:
#             del phonebook[name]
#             print("Contact deleted successfully!")
#         else:
#             print("Contact not found!")

#     # DISPLAY ALL
#     elif choice == "5":
#         print("\nAll Contacts:")
#         for contact in phonebook.values():
#             print("Name:", contact["name"], "| Phone:", contact["phone"])

#     # EXIT
#     elif choice == "6":
#         print("Exiting program...")
#         break

#     else:
#         print("Invalid choice! Please try again.")



while True:
    a=int(input("select your option:  \n 1.Add contact \n 2.view contact \n 3.uptade contact \n 4. delete contact \n5. exit"))
    if a==1:
        print("add")
        name = input("Enter name: ")
        phone = input("Enter phone number: ")

    if name in phonebook:
            print("Contact already exists!")

    elif a==2:
        print("view contact")
        name = input("Enter name to search: ")
        if name in phonebook:
            print("Contact Found:")
            print("Name:", phonebook[name]["name"])
            print("Phone:", phonebook[name]["phone"])
        else:
            print("Contact not found!")

    elif a==3:
        print("update contact")
        name = input("Enter name to update: ")

        if name in phonebook:
            new_phone = input("Enter new phone number: ")
            phonebook[name]["phone"] = new_phone
            print("Contact updated successfully!")
        else:
            print("Contact not found!")
    elif a==4:
        print("delete contact")
        name = input("Enter name to delete: ")

        if name in phonebook:
            del phonebook[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found!")
    elif a==5:
        break
    else:
        print("invalid Option")

