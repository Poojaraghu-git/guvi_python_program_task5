from datetime import datetime
#get date now
dt = datetime.now()
print("Current date and time is: " ,dt)

#function to get the year , month, day
extrac_date =  lambda date: (date.year, date.month, date.day)
result = extrac_date(dt)

print("The extract of year,month,day is: " ,result)