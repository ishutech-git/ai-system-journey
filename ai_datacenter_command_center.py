print("<<<AI DATACENTER COMMAND CENTER>>>")

total_prompts= 0
total_cost= 0.0

while True :
   print("[1] CALCULATE GPU REQUIRMENT.")
   print("[2] ROUTE LIVE AI PROMPT.")
   print("[3] SCAN GPU HEALTH CLUSTER.")
   print("[4] SHUTDOWN AND PRINT REPORT.")
   command= input("SELECT (1/2/3/4) :")

   if command == "1":
       model_size=float(input("Enter your current model size :"))
       gpu_vram=int(input("Enter your current gpu vram :"))

       vram_needed= model_size * 2 * 1.2
       gpu_needed= int(-(-vram_needed // gpu_vram))
       print("RESULT: You needed" ,gpu_needed, "GPU'S ",vram_needed,"GB VRAM total).")
   
   elif command == "2":
       task= input("Enter you task (code/chat:")
       plan= input("Enter your plan (free/pro):")
   
       if task == "code" and plan == "pro":
           print("-> ROUTED TO 70B HIGH MODEL (+$0.05).")
           total_cost= total_cost + 0.05
       elif task == "code" and plan  == "free":
           print("-> ROUTED TO 8B LIGHT MODEL (+$0.01).")
           total_cost= total_cost + 0.01
       elif task == "chat":
           print("->ROUTED TO 2B SUPER LIGHT MODEL (+$0.002).")
       else:
           print("-> INVAILID TEXT, PLEASE TRY AGAIN")
           continue

       total_prompts= total_prompts + 1

   elif command == "3":
       gpu_scan=int(input("how many gpu's to scan? :"))
       for gpu in range (1, gpu_scan + 1):
           if gpu == 2 :
               print("GPU {gpu}: HIGH TEMP (84C)")
           else :
               print("GPU {gpu}: Healthy (62C)")

   elif command == "4":
       print("SHUTTING DOWN...")
       break

print("===SESSION SUMMARY===")
print("RESULTS : TOTAL PROMPTS HANDLED :" ,total_prompts)
print("RESULTS : TOTAL COST :" ,total_cost) 