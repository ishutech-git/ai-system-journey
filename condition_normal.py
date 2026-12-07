print("====TRAFFIC SPEED CHECK===")

speed = int(input("Enter your speed :"))

if speed > 100 :
    print("Overspeed!!! Challan Katega")
elif speed >= 70 :
    print("Keep Driving,You Are Safe")
else :
   print("slow Down")