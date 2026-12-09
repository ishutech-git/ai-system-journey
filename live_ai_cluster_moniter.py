print("<<<<<LIVE DISTRIBUTED AI SERVER ENGINE>>>>>")

total_prompt_served= 0
total_cost_usd= 0.0
total_gpus= 4

while True:
   print("[1] SEND AI PROMPT [2] SCAN ALL GPU'S [3] SHUTDOWN SERVER")
   choice= input("Select (1/2/3):")

   if choice == "1":
       task= input("Request (code/chat):").lower()
       plan= input("Select The Plan (free/pro):").lower()

       if task == "code" and plan == "pro":
           print("->Routed to 70B Cluster (cost: $0.05)")
           total_cost_usd= total_cost_usd + 0.05
       elif task == "code" and plan == "free":
           print("->Routed to 8B Model (cost: $0.01)")
           total_cost_usd= total_cost_usd + 0.01
       elif task == "chat":
           print("->Routed to 2B Super Fast (cost: $0.002)")
           total_cost_usd= total_cost_usd + 0.002
       else:
           print("INVAILID REQUEST! DROPPED")
           continue 

       total_prompt_served= total_prompt_served + 1

   elif choice == "2":
       print("----Scanning GPU Cluster----")
       for gpu_id in range(1,total_gpus + 1):
           print("GPU" ,gpu_id, "ONLINE | TEMP: 60 | STATUS: HEALTHY")

   elif choice == "3":
       print("<<<SHUTTING DOWN THE SERVER>>>")
       break

   else:
       print("INVALID CHOICE, PLEASE SELECT: 1/2/3....")

print("<<<SESSION SUMMARY>>>")
print("Total Prompt Handled:" ,total_prompt_served)
print("Total GPU Cost: $" ,total_cost_usd )