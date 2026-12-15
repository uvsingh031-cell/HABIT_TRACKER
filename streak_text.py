import csv
import os
import datetime
#FOR HABIT ALL RECORDS WE ATTACHED A CSV FILE
def create_csv():
   with open('habit.csv','w',newline="") as file:
      write=csv.writer(file)
      write.writerows([["HABIT ID","HABIT NAME","STREAK","TITLE","HABIT START DATE","HABIT END DATE"]])
   with open ('pause_resume.csv','w',newline="") as file:
      write=csv.writer(file)
      write.writerows(["ID","SIGNAL"])

def append():
   with open('habit.csv','a',newline="") as f:
      write=csv.writer(f)
      id = input("ENTER HABIT ID::")
      name = input("ENTER HABIT NAME::")
      start_date = datetime.date.today()
      end_date = 0
      streak = 0
      title = input("ENTER HABIT TITLE::")
      write.writerows([[id, name, streak, title, start_date, end_date]])
   with open('pause_resume.csv','a',newline="") as file:
      write=csv.writer(file)
      ID = id
      SIGNAL = 1
      write.writerows([[ID,SIGNAL]])

def pause(habit_id):
   with open ('pause_resume.csv','r') as f:
      reads = csv.reader(f)
      read = list(reads)
      for row in read:
         if row[0] ==  habit_id:
            row[1] = 0
   with open ('pause_resume.csv','r') as f:
      write = csv.writer(f)
      write.writerow(read)


def resume(habit_id):
   with open ('pause_resume.csv','r') as f:
      reads = csv.reader(f)
      read = list(reads)
      for row in read:
         if row[0] ==  habit_id:
            row[1] = 0
   with open ('pause_resume.csv','r') as f:
      write = csv.writer(f)
      write.writerow(read)


def read():
   with open('habit.csv','r') as f:
      read=csv.reader(f)
      for row in read:
         print(row)


def update_streak(habit_id):
   with open ('habit.csv','r')as f:
      reads = csv.reader(f)
      read = list(reads)
      for row in read:
       if(row[5]!= '0'):
        if row[0].strip() == (habit_id): # IF CONTINOUS STREAK MAKING
         if( datetime.date.fromisoformat(row[5]) == datetime.date.today()):
           print("ALREADY TICKED FOR TODAY")
         elif( datetime.date.fromisoformat(row[5]) != (datetime.date.today() - datetime.timedelta(days = 1))):
           row[2] = 1
         else:
            row[2] = int(row[2]) + 1
        else:
          print("HABIT ID DOES NOT EXISTS")
       elif ( row[5] == '0'):
        if row[0].strip() == (habit_id): 
            row[2] = int(row[2]) + 1
        else :
           print("NO FOLLOWING MENTION ID EXISTS")
       else:
          row[2] = 0
          row[5] = datetime.date.today()
       print("TOTAL STREAK OF :- ",row[2],"DAYS")
   with open('habit.csv','w') as f:
      write = csv.writer(f)
      write.writerows(read)
    

def delete(habit_id):
   with open('habit.csv','r') as f:
      read = csv.reader(f)
      rows = list(read)
      for i in range(len(rows)):
         if rows[i][0] == habit_id:
            del rows[i]
            break
   with open ('habit.csv','w') as f:
      write = csv.writer(f)
      write.writerows(rows)
         

   
while True:
 print("------------------------")        #HERE I AM CREATED A MANY AND ENTER SECTION ABOUT IT
 print("|    1. TICK TODAY     |")
 print("|    2. MANAGE HABIT   |")
 print("|    3. ANALYSIS       |")
 print("|    4. HISTORY        |")
 print("|    5. EXIT           |")
 print("------------------------")
 print("SELECT AN OPTION ACCORDING TO THEIR NUMBER")
 OPTION = int(input("SELECT FROM 1-5:::")) #HERE I AM TAKING INPUT ABOUT OPTIONS
 if(OPTION == 1):
    print("-------------------------------------------------------")
    print("|                 SELECT HABIT OPTION                 |")
    print("|               1. TICK TODAY                          |")
    print("|               2. RESUME / PAUSE                     |")
    print("|               3. DELETE HABIT                       |")
    print("|               4. EXIT                               |")
    print("-------------------------------------------------------")
    selected_option_1 = int(input("SELECT THE OPTION FROM 1-4:::"))
    read()
    print("-------------------------------------------------------")
    print("|                 SELECT HABIT ID                     |")
    print("-------------------------------------------------------")
    OPTION_OPTION = input("SELECT THE ID")

    if(selected_option_1 == 1):#for tick today
         print("TICKING TODAY")
         update_streak(OPTION_OPTION)
    elif(selected_option_1 == 2):#for pause/resume
        read()
        input_resume_pause = input("WHICH ID ADDRESS")
        print("-------------------------")
        print("|       1.PAUSE          |")
        print("|       2.RESUME         |")
        print("-------------------------")
        inn = int(input("WHICH ONE::"))
        if inn == 1:
          pause(input_resume_pause)
        elif inn ==2:
           resume(input_resume_pause)

    elif(selected_option_1 == 3):#for delete habit
        delete(str(OPTION_OPTION))
    elif(selected_option_1 == 4):#for exit
        break
    else:
        print("SORRY THIS OPTION IS NOT AVAILABLE")


 elif(OPTION == 2):
    while True:
     if not os.path.exists('habit.csv'):
      create_csv()
     read()
     print("-------------------------------------------------------")
     print("|                 SELECT HABIT OPTION                 |")
     print("|               1. ADD HABIT                          |")
     print("|               2. DELETE HABIT                       |")
     print("|               3. EXIT                               |")
     print("-------------------------------------------------------")
     selected_option_2 = int(input("SELECT THE OPTION FROM 1-3:::"))

     if(selected_option_2 == 2):#for delete habit
      read()
      print("-------------------------------------------------------")
      print("|                 SELECT HABIT ID                     |")
      print("-------------------------------------------------------")
      OPTION_OPTION = int(input("SELECT THE ID"))
      delete(str(OPTION_OPTION))
     elif(selected_option_2 == 1):#for add habit
        append()
     elif(selected_option_2 == 3):#for exit
        break
     else:
        print("SORRY THIS OPTION IS NOT AVAILABLE")
 elif(OPTION == 5):#for exit
    break
 else:
    print("SORRY THIS OPTION IS NOT AVAILABLE")

 