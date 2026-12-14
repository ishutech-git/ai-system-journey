# A LIST [] containing 3 server Dictionaries {}

servers= [
   {"name": "Server1", "load": 50, "online": True},
   {"name": "Server2", "load": 95, "online": True},
   {"name": "Server3", "load": 0, "online": False}
]

print("===Checking All Servers===")
for server in servers :
   if server["online"] == False:
       print(f"{server['name']}: OFFLINE -> Alerting engineer")
   elif server["load"] > 80 :
       print(f"{server['name']}: OVERLOADED ({server['load']}) Redirecting traffic!")
   else:
       print(f"{server['name']}: HEALTHY ({server['load']})")