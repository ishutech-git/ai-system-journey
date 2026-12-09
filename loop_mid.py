total_requests=0

while True :
    command=input("Enter 'send' to process request and 'exit' to stop").lower()

    if command == "exit" :
        print("Shut down Server")
        break
    elif command == "send" :
        total_requests=total_requests + 1
        print("Request" ,total_requests, "Processed     Successfully!")
    else:
        print("INVALID, TRY AGAIN")

print("FINAL REPORT: Total Request Handled" ,total_requests)