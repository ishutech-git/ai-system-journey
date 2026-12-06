print("=====DISTRIBUTED AI CLUSTER ARCHITECH====")

#capture live cluster detail
client_name= input("Enter The Client Name :")
model_params_billion= int(input("Enter Model Size In Billion :"))
gpu_vram_gb= int(input("Enter GPU VRAM In GB :"))
gpu_hourly_cost= float(input("Enter Cloud GPU Cost per Hour In USD :"))

#Architecture Memory Math
raw_model_vram= model_params_billion * 2
total_vram_required= raw_model_vram * 1.20

# Calculate Minimum GPU Needed
gpus_needed= int(-(-total_vram_required // gpu_vram_gb))
monthly_cost_usd= gpus_needed * gpu_hourly_cost * 24 * 30

# Output Executive Memory
print("\n--- ARCHITECTURE REPORT FOR", client_name.upper(), "---")
print(f"Total VRAM Required (with KV-Cache): {total_vram_required:.1f} GB")
print(f"Minimum GPUs Needed (Tensor Parallel): {gpus_needed}x {gpu_vram_gb}GB GPUs")
print(f"Estimated Monthly Server Bill: ${monthly_cost_usd:,.2f}/month") 