#Sample dictionary
Student = [ {"name" : "Ajay" , "age": "15"} ,
            {"name" : "Nisha" , "age": "17"} ,
            {"name" : "Yash" , "age": "19"} ,
            {"name" : "Raja" , "age": "14"}
            ,{"name" : "Krish" , "age": "20"} ]
print("Student list: ", Student)

#filter out age less than 18
age_less_than_18 = list(filter(lambda person : person["age"] < "18" , Student))
print("Students age less than 18 are: " ,age_less_than_18)

#filter out age greater than 18
age_greater_than_18 = list(filter(lambda person : person["age"] >= "18" , Student))
print("Students age greater than 18 are: " ,age_greater_than_18)

#map the names of age greater than 18
result = list(map(lambda person : person["name"] , age_greater_than_18))
print("Students name greater than 18 are: " , result)

