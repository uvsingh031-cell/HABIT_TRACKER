import csv
import os
import datetime
import pandas as pad
#FOR HABIT ALL RECORDS WE ATTACHED A CSV FILE
def create_csv():
   with open('habit.csv','w',newline="") as file:
      write=csv.writer(file)
      write.writerows([["HABIT ID","HABIT NAME","STREAK","TITLE","HABIT START DATE","HABIT END DATE"]])
   with open ('pause_resume.csv','w',newline="") as file:
      write=csv.writer(file)
      write.writerows([["ID","SIGNAL"]])
   with open ('history_all.csv','w',newline="") as file:
      write=csv.writer(file)
      write.writerows([["HABIT ID","HABIT NAME","STREAK","TITLE","HABIT START DATE","HABIT END DATE"]])

def title():
    with open('habit.csv','r') as f:
        read = csv.reader(f)
        rows = list(read)
        for row in rows:
           if int(row[2]) == 0:
            row[3] = "NEW_BABE"
           elif int(row[2]) >= 1 and int(row[2]) <= 3:
            row[3] = "STARTER"
           elif int(row[2]) >= 4 and int(row[2 ]) <= 7:
            row[3] = "BEGINNER"
           elif int(row[2]) >= 8 and int(row[2]) <= 14:
            row[3] = "CONSISTENT"
           elif int(row[2]) >= 15 and int(row[2]) <= 29:
            row[3] = "DISCIPLINED"
           elif int(row[2]) >= 30 and int(row[2]) <= 59:
            row[3] = "PRO_GRINDER"
           elif int(row[2]) >= 60 and int(row[2]) <= 99:
            row[3] = "UNSTOPPABLE"
           else:
            row[3] = "LEGEND"
    with open('habit.csv','w',newline="") as f:
        write = csv.writer(f)
        write.writerows(rows)

def append():
   with open('habit.csv','r') as f:
        read = csv.reader(f)
        rows = list(read)
        id = len(rows) + 1
   name = input("ENTER HABIT NAME::")
   start_date = datetime.date.today()
   end_date = 0
   streak = 0
   title = 'baby'
   with open('habit.csv','a',newline="") as f:
       write=csv.writer(f)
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
   with open ('pause_resume.csv','w',newline="") as f:
      write = csv.writer(f)
      write.writerows(read)


def resume(habit_id):
   with open ('pause_resume.csv','r') as f:
      reads = csv.reader(f)
      read = list(reads)
      for row in read:
         if row[0] ==  habit_id:
            row[1] = 1
   with open ('pause_resume.csv','w',newline="") as f:
      write = csv.writer(f)
      write.writerows(read)


def read():
   with open('habit.csv','r') as f:
      read=csv.reader(f)
      for row in read:
         print(row)

def save():
   with open('habit.csv','r') as f:
      read =csv.reader(f)
      rows = list(read)
   with open('history_all.csv','a',newline="") as f:
        write = csv.writer(f)
        write.writerows(rows)


def history_all():
    with open ('habit.csv','r') as f:
      read = csv.reader(f)
      rows = list(read)
    with open('history_all.csv','a',newline="") as f:
        write = csv.writer(f)
        write.writerows(rows)
    data = pad.read_csv('history_all.csv')
    data = data.drop_duplicates()
    data.to_csv('history_all.csv', index=False)

    with open('history_all.csv','r') as f:
      read = csv.reader(f)
      for row in read:
         print(row)



def update_streak(habit_id):
   with open ('habit.csv','r')as f:
      reads = csv.reader(f)
      read = list(reads)
      for row in read:
         if row[0].strip() == habit_id:
           if row[5] == '0':
             row[2] = int(row[2]) + 1
             row[5] = datetime.date.today()
             print("TICKED FOR TODAY SUCCESFULLY")
             break
           elif datetime.date.fromisoformat(row[5]) == datetime.date.today():
             print("ALREADY YOU TICKED FOR TODAY ! SO GET IT BACK TOMOORROW!!")
             break
           elif datetime.date.fromisoformat(row[5]) != (datetime.date.today() - datetime.timedelta(days = 1)):
             print("YOU LOST A STRAK STARTING AGAIN ")
             row[2] = 0
             row[5] = datetime.date.today()
             break
           elif datetime.date.fromisoformat(row[5]) == (datetime.date.today() - datetime.timedelta(days = 1)):
                row[2] = int(row[2]) + 1
                row[5] = datetime.date.today()
                print("YOU HAVE A STREAK OF",row[2],"DAYS")
                break
           else:
              print("INVALID STUFF")
   with open('habit.csv','w',newline="") as f:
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
   with open('pause_resume.csv','r') as file:
       read = csv.reader(file)
       row = list(read)
       for i in row:
          if row[0]==habit_id:
             del row[i]
             break
   with open('habit.csv','w',newline="") as file:
      write = csv.writer(f)
      write.writerows(row)  

   
while True:
 save()
 title()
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
   while True:
    save()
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
         save()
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
        save()
    elif(selected_option_1 == 3):#for delete habit
        delete(str(OPTION_OPTION))
        save()
    elif(selected_option_1 == 4):#for exit
        break
    else:
        print("SORRY THIS OPTION IS NOT AVAILABLE")


 elif(OPTION == 2):
    while True:
     save()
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
      save()
     elif(selected_option_2 == 1):#for add habit
        append()
        save()
     elif(selected_option_2 == 3):#for exit
        break
     else:
        print("SORRY THIS OPTION IS NOT AVAILABLE")

 elif(OPTION == 4):
   while True:
    save()
    print("-------------------------------------------------------")
    print("|                 SELECT HABIT OPTION                 |")
    print("|               1. HISTORY                             |")
    print("|               2. EXIT                                |")
    print("-------------------------------------------------------")
    selected_option_4 = int(input("SELECT THE OPTION FROM 1-2:::"))
    if(selected_option_4 == 1):#for history
     print("-------------------------------------------------------")
     print("|   1.ALL HABIT HISTORY RECORDS                         |")
     print("|   2.OLDEST TO NEWEST RECORDS ARE DISPLAYED HERE       |")
     print("|   3.NEWEST TO OLDEST RECORDS ARE DISPLAYED HERE       |")
     print("|   4.LONGEST STREAK TO SHORTEST STREAK                 |")
     print("|   5.EXIT                                              |")
     print("-------------------------------------------------------")
     selected_option_4_1 = int(input("SELECT THE OPTION FROM 1-5:::"))
     if (selected_option_4_1 == 1):#for all habit history records
      history_all()
    #  elif (selected_option_4_1 == 2):#for oldest to newest records are displayed here
    #     oldest_to_newest()
    #  elif (selected_option_4_1 == 3):#for newest to oldest records are displayed here
    #     newest_to_oldest()
    #  elif (selected_option_4_1 == 4):#for longest to shortest streak
    #     longest_to_shortest_streak()
     elif (selected_option_4_1 == 5):#for exit
        break

 elif(OPTION == 5):#for exit
    break
 else:
    print("SORRY THIS OPTION IS NOT AVAILABLE")

 