school={"maths":94,"english":93,"science":89,"history":90}
print(school)
print(type(school))#datatype
print (school.keys())
print(school.values())
print(school.items())

for i in school:
    print(i)#prints keys

for i in school:
    print(i,school[i])#prints keys and values

print("maths"in school)#checks if the key is there
print("DT"in school)
print("english"not in school)

ask=input("Name a subject ")


if ask in school:
    print("Yes it is there")
else:
    print("No it is not there")

print(school["english"])#value of english

enter=input("name a subject " )
print(school[enter])

school["DT"]=88
print(school)
school["history"]=95
print(school)