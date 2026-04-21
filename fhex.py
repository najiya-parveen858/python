fp=open("MyFile.txt","r")
print("My File content before write")
print(fp.read())
fp.write("New String")

fp.close()
fp=open("MyFile.txt","w")
fp.write("new String")
fp.close()
fp=open("MyFile.txt","r")
print(fp.read())

fp=open("MyFile.txt","r+")
print(fp.read())