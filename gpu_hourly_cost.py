#GPU Hourly cost checking

#cluster input

total_gpu= 12
vram_per_gpu=128
gpu_hourly_cost= 1.24 #In USD
memory_model_needed_gb= 150

#Calculating Cluster inputs

total_cluster_vram= total_gpu * vram_per_gpu
total_hourly_cost= total_gpu * gpu_hourly_cost
daily_cost_inr= total_hourly_cost * 24 * 84

print("TOTAL CLUSTER VRAM :" ,total_cluster_vram ,"GB")
print("Hourly_burn :" ,total_hourly_cost ,"hr")
print("Daily_Cloud_Bill :" ,daily_cost_inr ,"day")

