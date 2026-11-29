import time 

timestamp = time.strftime("%H:%M:%S")
print("Current timestamp:", timestamp)

timestamp = time.strftime("%H")
print("Current Hour:", timestamp)

timestamp = time.strftime("%M")
print("Current Minute:", timestamp)

timestamp = time.strftime("%S")
print("Current Second:", timestamp)

if timestamp < "06:00:00" and timestamp > "11:59:59":
    print ("Good morning!")

else:
    print ("No greeting for you!")    