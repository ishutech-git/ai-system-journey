#Checking Student Pass Or Fail By Marks And Attendance

print("====M.D Jian Inter College Final Year Results===")

marks= int(input("Enter your marks :"))
attendance= int(input("Enter your attendance :"))

if marks >=33 and attendance >=75 :
    print("RESULTS: CONGRATULATIONS, YOU ARE PASSED!!!")
elif marks >=33 and attendance <=75 :
    print("RESULTS: HOLD ON!!, YOU ARE PASSED BUT ATTENDANCE IS LOW")
else:
    print("RESULTS: YOU ARE FAILED !, BETTER LUCK NEXT TIME KEED HARD WORK")