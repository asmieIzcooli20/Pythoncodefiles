city= input("What city do you live in?")
temp= float(input("What is the temprature?"))
if temp > 35:
    print("Warning! Its scortching hot outside!")

if temp > 25:
    print("Great day to go outside!")
else:
    print("Grab a jacket before you go out")

if temp > 35:
    print("Scortching Hot!")
elif temp > 25:
    print("Warm and Sunny!")
elif temp > 15:
    print("Cool and Breezy!")
else:
    print("Cold!")
import datetime
import calendar
dt= datetime.datetime.now()
print("City name and time")
cc= calendar.calendar(dt.year)
print(cc)