print("===AI SMART TRFFIC ROUTER===")

task= input("Enter Your Task ( code / chat ) :").lower()
plan=input("Enter Your Plan ( free / pro ) :").lower()

if task == "code" and plan == "pro" :
    print("Sending to: 70B High Model GPU (Super Fast GPU)")
elif task == "code" and plan == "free" :
    print("Sending to: 8B Balanced Model GPU (Light GPU)")
elif task == "chat" :
    print("Sending to: 2B Super Light Model GPU (Ultra Cheap GPU)")
else:
    print("ERROR: INVAILID TEXT , WRITE ONLY CODE AND PLAN")