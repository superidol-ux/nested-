print("===========================")
print("    Welcome to ride Builder")
print("===========================")

print("step 1: pick your vehicle")
print(" 1. bike")
print(" 2. car")
print()

choice = int(input("enter 1 or 2"))
print()

if choice == 1:
 print("step 2 : pick your type of bike")
 print("1.scotter")
 print("2. Mountain bike")
 print()

 bike_type = int(input("enter 1 or 2 :"))
 print()

 if bike_type == 1:
  print("you picked a scotter")
  print("top speed: 80km/h")
  print("best for:city roads")
 else:
  print("you picked a Mountain bike ")
  print("top speed : 40 km/h")
  print("bets for: off-road trails")

elif choice == 2:
 print("step 2: pick your car type")
 print("1.sedan")
 print("2.SUV")
 print()

 car_type = int(input("enter 1 or 2 :"))
 print()

 if car_type == 1 :
  print("you picked a sedan")
  print("seats: 5")
  print('best for: Family trips')
 else:
  print("you picked an SUV")
  print("seats:7")
  print("best for: off road adventures")

else:
  print("that was not a valid choice!")
  print("please enter 1 for bike 2 for car")

print("===========================")
print("    your custom ride is ready   ")
print("          enjoy your journy  ")
print("===========================")