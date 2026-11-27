 # project Journal
import time
import os
from datetime import datetime
journals=[] #temporary storage



user_name=(input("Enter Your Name: "))
print(f"Username: {user_name} ")
time.sleep(1.5)
print(f"Logging {user_name}")
time.sleep(1)
print("Logging in Success! ")

print(" You are inside Journal ...")
os.system("clear")
print("1.Add Journal ")
print("2.View Journal")
print("press (1,3,4,5) to continue Journaling")

while True:
    user_decision = input("Enter a option: ")
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
    if user_decision=="1":
        os.system("clear")
        print(r"""
              _  ____  _    _ _____  _   _          _      
             | |/ __ \| |  | |  __ \| \ | |   /\   | |     
             | | |  | | |  | | |__) |  \| |  /  \  | |     
         _   | | |  | | |  | |  _  /| . ` | / /\ \ | |     
        | |__| | |__| | |__| | | \ \| |\  |/ ____ \| |____ 
         \____/ \____/ \____/|_|  \_\_| \_/_/    \_\______|
        """)
        journal=input("Journal: ")
        second_list=[journal,current_time]
        journals.append(second_list)
        os.system("clear")

    elif user_decision=="2":
        print("------------------------------------------------------------")
        print(f"{journals[0][1]}")
        print(f"\nJournal: {journals[0][0]}")









