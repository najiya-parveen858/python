import pymysql

#creating connection with mysql server/creating connection instance
con=pymysql.connect(host="localhost",user="root",password="root",port=3306)

print("python program  connected to mysql server")

# #creating cursor instance for selecting and exicuteing mysql queris 
cursor=con.cursor()

# #executing db creation query
cursor.execute("create database sampledb")
print("DB created!")

# #execute table creation query
cursor.execute("create table student(id int primary key auto_increment,sname varchar(60) not null,age int,phone bigint,batch varchar (20),place varchar(50))")
print("table created")



query="insert into student values(null,'jithin',19,9087654322,'bsc cs','calicut'),(null,'manu',20,8790654321,'msc cs','kochi')"
query="update student set age=21 where id=5"
query="delete from student where id=5"
cursor.execute(query)
con.commit()
print("rows created")
print("rows updated")
print("row deleted")

query="select * from student"
cursor.execute(query)
data=cursor.fetchall()
for i in data:
    print(i)


query="select * from student where id=4"
cursor.execute()
data=cursor.fetch



# query="select * from student where id=4"
# cursor.execute(query)
# data=cursor.fetchone()
# print(data)

