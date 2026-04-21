orders=[{"product":"laptop","price":50000},
        {"product":"mouse","price":500},
        {"product":"keyboard","price":1500},
        {"product":"monitor","price":12000},

]
from functools import reduce
a=list(map(lambda n:n["price"],orders))
revenue=reduce(lambda x,y:x+y,a)
print("Revenue=",revenue)
expensive=reduce(lambda x,y:x if x["price"] else y,orders)
print("most expensive product=",expensive["product"])

attendence={"rahul":"09:10","anu":"08:55","vishnu":"09:30","meera":"08:45"}
late=filter(lambda n:attendence[n]>"09:00",attendence)
print("checked in after 09:00=",list(late))



























