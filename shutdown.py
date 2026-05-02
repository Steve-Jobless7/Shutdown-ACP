import os

choice = input("Do you want to shutdown? yes or no: ")

if choice == "yes":
    os.system("shutdown /s /t 1")
else:
    print("System will not shutdown")