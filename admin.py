from database import connection
def add_question():
    con=connection()
    cursor=con.cursor()
    q1=input("Enter the question:")
    o1=input("option1:")
    o2=input("option2:")
    o3=input("option3:")
    o4=input("option4:")
    answer=int(input("enter the correct answer(1-4):"))
    tech=input("enter the technology:")
    cursor.execute("insert into questions(question,opt1,opt2,opt3,opt4,answer,technology)values(%s,%s,%s,%s,%s,%s,%s)",(q1,o1,o2,o3,o4,answer,tech))
    con.commit()
    con.close()
    print("successfully added the question")
def modify_question():
    con=connection()
    cursor=con.cursor()
    q_id=input("enter the questions id to modify:")
    n_q1=input("Enter the new question:")
    o1=input("new option1:")
    o2=input("new option2:")
    o3=input("new option3:")
    o4=input("new option4:")
    answer=int(input("enter the correct answer(1-4):"))
    tech=input("enter the technology:")
    cursor.execute("update questions set question=%s,opt1=%s,opt2=%s,opt3=%s,opt4=%s,answer=%s,technology=%s where ID=%s",(q1,o1,o2,o3,o4,answer,tech,q_id))
    con.commit()
    con.close()
    print("successfully modified the question")
def delete_question():
    con=connection()
    cursor=con.cursor()
    q_id=input("enter the question id to delete:")
    cursor.execute("delete from questions where ID=%s",(q_id,))
    con.commit()
    con.close()
    print("delete the question")
def view_all_question():
    con=connection()
    cursor=con.cursor()
    cursor.execute("select * from questions")
    for r in cursor.fetchall():
        print(f"ID:{r[0]} | q:{r[1]} | 1:{r[2]} | 2:{r[3]} | 3:{r[4]} | 4:{r[5]} | answer{r[6]} | tech:{r[7]}")
    con.close()
def view_all_users():
    con=connection()
    cursor=con.cursor()
    cursor.execute("select * from results")
    for r in cursor.fetchall():
        print(f"ID:{r[0]} | name:{r[1]} | mobile:{r[2]} | score:{r[3]} | tech:{r[4]} | time_taken:{r[5]}")
    con.close()
def admin_menu():
    while True:
        print("***** ADMIN INFORATION *****")
        print("1.add question")
        print("2.modify question")
        print("3.delete question")
        print("4.view_all_question")
        print("5.view_all_users")
        choice=input("enter the choice:")
        if(choice=="1"):
            add_question()
        elif(choice=="2"):
            modify_question()
        elif(choice=="3"):
            delete_question()
        elif(choice=="4"):
            view_all_question()
        elif(choice=="5"):
            view_all_users()
        else:
            print("enter the valid choice")
