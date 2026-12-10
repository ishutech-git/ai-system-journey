print("<<< LIVE AI CLUSTER ENGINE>>>")

total_request_handled= 0
total_cost_usd= 0.0
total_gpus= 4

while True:
   print("[1] TALK TO CHAT OR CODING [2] SCAN ALL GPU'S [3] STOP")
   choice=input("SELECT: (1/2/3) :")

   if choice == "1" :
       print("<<<<SELECT YOUR TASK AND PLAN>>>>")
       task= input("Select Task (code/chat) : ").lower()
       plan= input("Select plan (free/pro) : ").lower()

       if task == "code" and plan == "pro" :
           print("-> Routed to 70B Heavy Model ($0.5 cost)")
           total_cost_usd= total_cost_usd + 0.05
       elif task == "code" and plan == "free" :
           print("-> Routed to 8B Light Model ($0.02 cost)")
           total_cost_usd= total_cost_usd + 0.02
       elif task == "chat" :
           print("-> Routed to 2B Super Light Model ($0.002 cost)")
           total_cost_usd= total_cost_usd = 0.002
       else :
           print("INVAILID TEXT, DROPPED")
           continue
 
       total_request_handled= total_request_handled + 1

   elif choice == "2" :
       print("<<<CHECKING ALL GPU'S>>>")
       for gpu_id in range (1 , 5) :
           print("GPU" ,gpu_id," ONLINE | TEMP :60 | HEALTH :GOOD")
   
   elif choice == "3" :
       print("SHUTING DOWN THE SYSTEM")
       break

   else:
       print("INDVALID TEXT, TRY AGAIN")

print("SESSION SUMMARY")
print("TOTAL REQUEST HANDLED :" ,total_request_handled)
print("TOTAL COST USD :" ,total_cost_usd)
           
       