print("-_-COMMON CHECKING TOTAL GPU REQUEST-_-")

total_requests= 0

while True:
   command=input("Enter 'send' To Proceed Request or 'scan' To Check GPU and 'exit' To Stop :").lower()

   if command == "send" :
       print("RESULTS : PROCEED SUCCESSFULLY!")
       total_requests = total_requests + 1
   elif command == "scan" :
       print("RESULTS : GPU TEMP-60 | HEALTH-GOOD |")
   elif command == "exit" :
       print("SYSTEM IS SHUTING DOWN")
       break
   else :
       print("INVAILID TEXT, TRY AGAIN")

print("FINAL RESULT : TOTAL REQUEST HANDLED ",total_requests)