print("=== DISTRIBUTED GPU CLUSTER LOAD BALANCE===")
  
#1. Live GPU Fleet (List Of Dictoinaries)
gpu_cluster= [
   {"id": "GPU-A100_01", "free_vram": 50, "active_jobs": 3},
   {"id": "GPU-A100_02", "free_vram": 88, "active_jobs": 1},
   {"id": "GPU-A100_03", "free_vram": 25, "active_jobs": 4}
]

#2. Waiting line for incoming Ai requests (list)
job_queue=[]

while True:
   print("\nOption: [1] Add job to queue [2] Schedule Next Job [3] View GPUs [4] Exit")
   choice= input("SELECT (1/2/3/4):")

   #Option 1. Put a new AI request into the waiting queue
   if choice == "1":
       job_name= input("AI Job Name: ")
       vram_needed= int(input("Vram needed in GB: "))
       job_queue.append({"job": job_name, "vram": vram_needed})
       print(f"Queued '{job_name}'. Job remaining in list: {len(job_queue)}")

   #Option 2. Pull the first job from queue an find the GPU with MOST Free Vram
   elif choice == "2":
       if len(job_queue) == 0:
           print("Queue Is empty! No jobs waiting")
           continue   

       current_job= job_queue.pop(0) #First In, First OUT
       print(f"\nScheduling '{current_job['job']}' (Needs {current_job['vram']}GB)...")

       #Scan All GPU to find the one with the highest free_vram
       best_gpu= gpu_cluster[0]
       for gpu in gpu_cluster:
           if gpu["free_vram"] > best_gpu["free_vram"]:
               best_gpu= gpu

       #Check IF that best GPU actually has enough space
       if best_gpu["free_vram"] >= current_job["vram"]:
           best_gpu["free_vram"]= best_gpu["free_vram"] - current_job["vram"]
           best_gpu["active_jobs"] = best_gpu["active_jobs"] + 1
           print(f"SUCCESS -> Sent to {best_gpu["id"]}! Free VRAM Left is {best_gpu["free_vram"]}GB....")
       else:
           print(f"Not enough VRAM on any GPU! Max free is {best_gpu["free_vram"]}GB...")

       #Option 3. Display live status of every GPU Dictionary
   elif choice == "3":
       print("\n---LIV GPU TELEMETRY---")
       for gpu in gpu_cluster:
           print(f"{gpu['id']} | Free Vram: {gpu['free_vram']} | Active Jobs: {gpu['active_jobs']}")

       #Option 4. Shutdown
   elif choice == "4":
       print("Shutting Down Load Balance")
       break

   else:
       print("INvailid Option! Please Type 1, 2, 3, or 4. ")
     