import pymysql
con=pymysql.connect(host="localhost",user="root",password="root",port=3306,database="contact")
cursor=con.cursor()

def addcontact(uname,phone):
    query=f"insert into phonebook values(null,'{uname}',{phone})"
    cursor.execute(query)
    con.commit()
    print("contact added...")

# def viewcontact(uname,phone):
#     query=f"insert into phonebook values(null,'{uname}',{phone})"
#     cursor.execute(query)
#     con.commit()
#     print("contact added")


def viewcontact():
    cursor.execute("select * from phonebook")
    data=cursor.fetchall()
    for i in data:
        print(i)


def deletecontact(id):
    query=f"delete from phonebook where id={id}"
    cursor.execute(query)
    con.commit()
    print("contact deleted")


while True:
    opt=input("enter your option : \n 1.add contact \n 2.view contact \n3.delete \n 4 exit\n=>")
    if opt=="1":
        print("add contact")
        uname=input("enter contact name:")
        phone=input("enter phone number:")
        addcontact(uname,phone)
        print("------------------------------")
    elif opt=="2":
        print("view contact")
        viewcontact()
        print("--------------------------------------")
    elif opt=="3":
        print("delete contact")
        id=input("enter contact id to delete:")
        deletecontact(id)
        print("---------------------------------------------------")
    elif opt=="4":
        break
    else:
        print("invalid choice")
