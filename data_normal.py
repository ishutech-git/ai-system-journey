# LIST: ordered line inside square brackests []

waiting_list= ["Amit", "Sumit", "Rakesh"]
waiting_list.append("Vikas")
print(f"Full waiting list: {waiting_list}")
print(f"First In Waiting List: {waiting_list[0]}")

served_user= waiting_list.pop(0)
print(f"SERVED: {waiting_list[0]}")
print(f"Remaining waiting list: {waiting_list}")

# DICTIONARY: Key-Value profile card in curly braces {}

gpu_card= {
   "name": "NVIDIA100",
   "vram_gb": 80,
   "online": True
}
print(f"GPU Memory: {gpu_card["vram_gb"]}")
gpu_card["vram_gb"]= 65
print(f"Updated GPU Card: {gpu_card}")