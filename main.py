from student_login import stu_info
from admin import admin_menu
def main_menu():
    while True:
        print("************ QUIZ MANAGEMENT SYSTEM ***************")
        print("1.admin_menu")
        print("2.student menu")
        print("3.exit")
        choice=input("enter the choice:")
        if(choice=="1"):
            admin_menu()
        elif(choice=="2"):
            stu_info()
        elif(choice=="3"):
            print("exiting from the QUIZ MANAGEMENT SYSTEM")
            break
        else:
            print("please! enter the valid choice")

main_menu()
