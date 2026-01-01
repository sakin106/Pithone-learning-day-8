#Learing About Dictionary
info = {
    "Key" : "Value",
    "Name" : "hjdfgsdfhjs",
    "Learning" : "Code" ,
    "Age" : 30,
    "Subject" : ["pythone", "C", "Java"],
    "Touple" :("Dictionary", "Set"),
    12.66 : 89785
 }
print(info)
info["Name"] = "Sakin"
info["Surname"] = "Jabed"
print(info)
#Null Dictionary and how to assign
null_dict = {}
print(null_dict)

null_dict["Name: "] = "Sakin Bin Jabed"
print(null_dict)

#nested dictionary 
students = {
    "Name" : "Sakin Bin Jabed",
    "ID" : "241-15-106",
    "subjects": {
        "Phy" : 80,
        "che" : 88,
        "Mat" : 95 
    }
}
print(students)
print(students["subjects"])

#methods
print(students.keys())
print(list(students.keys()))
print(len(students))

print(students.values())
print(students.items())

#Learning Sets

collection = {1,2,3,4,2,3,4, "hello", "hello", "hello"}

print(collection)
print(type(collection))
print(len(collection))

#empty set

collection = set()
print(collection)
print(type(collection))