students=[
    {"name":"amal","age":20,"batch":"bsc cs","score":180},
    {"name":"vimal","age":19,"batch":"bsc cs","score":120},
    {"name":"Anu","age":18,"batch":"bca","score":140},
    {"name":"anna","age":22,"batch":"msc cs","score":180},
    ]
#wap  to print names of every students as a list
# names=list(map(lambda n:n["name"]),students)
# print(names)
#wap to find the average score of students from given students

# from functools import reduce
# totalscore=reduce(lambda x,y:x+y["score"],students,0)
# print(totalscore)
# avgscore=totalscore/len(students)
# print(f"average score= {avgscore}")

#wap to print names of students from bsc cs
# course=list(filter(lambda x:x["batch"]=="bsc cs",students))
# stu=list(map(lambda n:n["name"],course))
# print(stu)
# print(course)

#wap to find the avgscore age of student from bsc cs
# from functools import reduce
# bsccs=list(filter(lambda x:x["batch"]=="bsc cs",students))
# total_age=reduce(lambda x,y:x+y["age"],bsccs,0)
# average_age=total_age/len(bsccs)
# print(average_age)


#wap to create a list of students whose age is less than 20
# age20=list(filter(lambda n:n["age"]<20,students))
# print(list(map(lambda n:n["name"],age20)))

#wap to find student with least score
# from functools import reduce
# lowestscore=reduce(lambda x,y:x if x["score"]<y["score"] else y,students)
# print(lowestscore)

