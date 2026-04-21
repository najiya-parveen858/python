ph_book={}
while True:
    c=int(input("select your option:\n 1.add contacts \n 2.view contact \n 3. update contact \n 4. delete contact \n 5. exit==>"))
    if c==1:
        print("add")
        b={}
        for i in range(1):
            name=("name")
            value=input("enter the name:")
            b.update({name:value})
            ph_no=("ph_no")
            num=input("enter the ph_no:")
            b.update({ph_no:num})
        for i in range(1):
            ph_book.update({value:b})
            print(ph_book)
    elif c==2:
        print("view")
        print(ph_book)
    elif c==3:
        name=input("enter name to update:")
        if name in ph_book:
            new_ph=input("enter new ph no:")
            ph_book[name][ph_no]=new_ph
            print("contact updated successfully")
        else:
            print("contact not found")
    elif c==4:
        print("delete")
        name=input("enter the name to delete:")
        if name in ph_book:
            ph_book.pop(name)
            print("contact dleted successfully")
        else:
            print("contact not found")
    elif c==5:
        break
    else:
        print("invlid option")