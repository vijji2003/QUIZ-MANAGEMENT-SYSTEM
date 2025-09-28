from database import connection
import time
def take_quiz():  
    con=connection()
    cursor=con.cursor()
    name=input("enter the user name:")
    mobile=input("enter the user mobile number:")
    tech=input("enter the user technologies like (python/java/c):")
    cursor.execute("select * from questions where technology=%s",(tech,))
    questions1=cursor.fetchall()
    if not questions1:
        print("no question found in this technology:")
        return
    score=0
    start_time=time.time()
    for q in questions1:
        print(f"\n Q:{q[1]}")
        print(f" 1.{q[2]} 2.{q[3]} 3.{q[4]} 4.{q[5]}")
        ans=input("enter the answer (1-4)")
        if(ans.isdigit() and int(ans)==q[6]):
            score+=1
    end_time=time.time()
    total_time=round(end_time-start_time,2)
    print(f"\n successfully quiz completed {name}!,your score{score}/{len(questions1)} and total time is taken is {total_time}s")
    cursor.execute("insert into results(student_name,mobile_no,score,technology,time_taken)values(%s,%s,%s,%s,%s)",(name,mobile,score,tech,total_time))
    con.commit()
    con.close()
    #print("successfully results are saved")
def stu_info():
    while True:
        print("***** STUDENT INFORMATION *****")
        print("1.take quiz")
        print("2.back to the main")
        choice=input("enter the choice")
        if(choice=="1"):
            take_quiz()
        elif(choice=="2"):
            break
        else:
            print("enter the valid choice")
            
    
