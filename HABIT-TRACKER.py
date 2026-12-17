import csv
import os
import datetime
import pandas as pad
import matplotlib.pyplot as mat

# 1. File Initialization (Pehli baar missing files ko headers ke saath banayega)
def ensure_header(filename, header):
    # 1. Agar file exist nahi karti, toh header ke saath bana dein
    if not os.path.exists(filename):
        with open(filename, 'w', newline="") as f:
            csv.writer(f).writerow(header)
        return

    # 2. Agar file pehle se hai, toh uski saari lines padhein
    with open(filename, 'r') as f:
        rows = list(csv.reader(f))

    # 3. Agar file bilkul khali hai, toh header daal dein
    if len(rows) == 0:
        with open(filename, 'w', newline="") as f:
            csv.writer(f).writerow(header)
    # 4. Agar pehli line header nahi hai (seedha data hai), toh upar header insert karein
    elif rows[0] != header:
        rows.insert(0, header)
        with open(filename, 'w', newline="") as f:
            csv.writer(f).writerows(rows)


def create_csv():
    ensure_header('habit.csv', ["HABIT ID", "HABIT NAME", "STREAK", "TITLE", "HABIT START DATE", "HABIT LAST DATE","TOTAL DAYS"])
    ensure_header('pause_resume.csv', ["ID", "SIGNAL"])
    ensure_header('history_all.csv', ["HABIT ID", "HABIT NAME", "STREAK", "TITLE", "HABIT START DATE", "HABIT LAST DATE","TOTAL DAYS"])

# 2. Streak ke hisaab se Title update
def title():
    with open('habit.csv', 'r') as f:
        rows = list(csv.reader(f))

    for row in rows[1:]:  # Header skip kiya
        if not row:
            continue
        streak = int(row[2])
        if streak == 0:
            row[3] = "NEW_BABE"
        elif 1 <= streak <= 3:
            row[3] = "STARTER"
        elif 4 <= streak <= 7:
            row[3] = "BEGINNER"
        elif 8 <= streak <= 14:
            row[3] = "CONSISTENT"
        elif 15 <= streak <= 29:
            row[3] = "DISCIPLINED"
        elif 30 <= streak <= 59:
            row[3] = "PRO_GRINDER"
        elif 60 <= streak <= 99:
            row[3] = "UNSTOPPABLE"
        else:
            row[3] = "LEGEND"

    with open('habit.csv', 'w', newline="") as f:
        csv.writer(f).writerows(rows)


# 3. Nayi Habit Add karna
def append():
    with open('habit.csv', 'r') as f:
        rows = list(csv.reader(f))
        id = len(rows)   # Nayi habit ka ID generate karna

    name = input("ENTER HABIT NAME:: ")
    start_date = datetime.date.today()
    end_date = 0
    streak = 0
    habit_title = "NEW_BABE"
    total_days = 0

    with open('habit.csv', 'a', newline="") as f:
        csv.writer(f).writerow([id, name, streak, habit_title, start_date, end_date,total_days])

    with open('pause_resume.csv', 'a', newline="") as file:
        csv.writer(file).writerow([id, 1])


# 4. Pause & Resume
def pause(habit_id):
    habit_id = str(habit_id).strip()
    with open('pause_resume.csv', 'r') as f:
        read = list(csv.reader(f))
    for row in read[1:]:
        if row and row[0].strip() == habit_id:
            row[1] = 0
            break
    with open('pause_resume.csv', 'w', newline="") as f:
        csv.writer(f).writerows(read)


def resume(habit_id):
    habit_id = str(habit_id).strip()
    with open('pause_resume.csv', 'r') as f:
        read = list(csv.reader(f))
    for row in read[1:]:
        if row and row[0].strip() == habit_id:
            row[1] = 1
            break
    with open('pause_resume.csv', 'w', newline="") as f:
        csv.writer(f).writerows(read)


# 5. Read Habits
def read():
    with open('habit.csv', 'r') as f:
        for row in csv.reader(f):
            print(row)


# 6. Save & History Sync (Bina duplicate header ke)
def save():
    with open('habit.csv', 'r') as f:
        rows = list(csv.reader(f))
    if len(rows) > 1:
        with open('history_all.csv', 'a', newline="") as f:
            csv.writer(f).writerows(rows[1:])  # Sirf data append hoga


def history_all():
    save()
    data = pad.read_csv('history_all.csv')
    # Ek HABIT ID ki purani duplicate rows hatakar sirf latest row rakhega
    data = data.drop_duplicates(subset=['HABIT ID'], keep='last')
    data.to_csv('history_all.csv', index=False)

    with open('history_all.csv', 'r') as f:
        for row in csv.reader(f):
            print(row)



# 7. Streak Update
def update_streak(habit_id):
    habit_id = str(habit_id).strip()
    today = datetime.date.today()
    yesterday = today - datetime.timedelta(days=1)

    with open('habit.csv', 'r') as f:
        readr = list(csv.reader(f))

    with open('pause_resume.csv', 'r') as file:
        read_pr = list(csv.reader(file))
    
    for rows in readr[1:]:
        if rows and rows[0].strip() == habit_id:
            for row in read_pr[1:]:
                if row and row[0].strip() == habit_id:
                    if row[1].strip() == '1':
                        last_date = rows[5].strip()
                        if last_date == '0':
                            rows[2] = int(rows[2]) + 1
                            rows[5] = str(today)
                            print("TICKED FOR TODAY SUCCESSFULLY")
                            rows[6] = int(rows[6]) + 1
                        elif datetime.date.fromisoformat(last_date) == today:
                            print("ALREADY YOU TICKED FOR TODAY ! SO GET IT BACK TOMORROW!!")
                        elif datetime.date.fromisoformat(last_date) == yesterday:
                            rows[2] = int(rows[2]) + 1
                            rows[5] = str(today)
                            print("YOU HAVE A STREAK OF", rows[2], "DAYS")
                            rows[6] = int(rows[6]) + 1
                        else:
                            print("YOU LOST A STREAK STARTING AGAIN")
                            rows[2] = 0
                            rows[5] = str(today)
                            rows[6] = int(rows[6]) + 1
                    else:
                        print("SORRY THIS HABIT IS PAUSED PLEASE RESUME IT FIRST")
                    break
            break
    with open('habit.csv', 'w', newline="") as f:
        csv.writer(f).writerows(readr)
    title()  # Streak badalte hi title bhi update hoga

def bar():
    data = pad.read_csv('history_all.csv')
    data = data.drop_duplicates(subset=['HABIT ID'], keep='last')
    x = data.iloc[:, 1].tolist()
    y = [int(val) for val in data.iloc[:, 2].tolist()]

    # Dark modern theme set karne ke liye
    mat.style.use('dark_background')
    mat.figure(figsize=(8, 5))

    # Har habit bar ke liye alag attractive colors
    colors = ['#00E5FF', '#FF4081', '#FFD740', '#69F0AE', '#7C4DFF', '#FF6E40']
    bar_colors = [colors[i % len(colors)] for i in range(len(x))]

    # 0 streak ko halka sa base bar (0.15) dikhane ke liye taaki label gayab na ho
    display_y = [val if val > 0 else 0.15 for val in y]

    bars = mat.bar(x, display_y, color=bar_colors, edgecolor='white', linewidth=1.2, width=0.5)

    # Har bar ke upar bold mein asli streak number likhne ke liye
    mat.bar_label(bars, labels=[f"{val} Days" for val in y], padding=5, fontsize=11, fontweight='bold', color='white')

    # Titles aur Labels styling
    mat.xlabel("HABIT NAME", fontsize=12, fontweight='bold', labelpad=10, color='#B0BEC5')
    mat.ylabel("CURRENT STREAK", fontsize=12, fontweight='bold', labelpad=10, color='#B0BEC5')
    mat.title("HABIT STREAK ANALYSIS", fontsize=15, fontweight='bold', pad=15, color='#00E5FF')

    # Top aur Right border hatane ke liye (clean look)
    ax = mat.gca()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # Y-axis ko thoda upar tak badhayein taaki upar likha number kate nahi
    max_y = max(display_y) if display_y else 1
    mat.ylim(0, max_y * 1.2)

    mat.grid(axis='y', linestyle='--', alpha=0.3)
    mat.tight_layout()
    mat.show()

    # Baaki charts par dark theme ka asar na pade isliye wapas default reset
    mat.style.use('default')

    


# 8. Delete Habit (Dono files se safely delete hoga)
def delete(habit_id):
  row = pad.read_csv('habit.csv')
  try:
   rows = row['HABIT ID'].isin([int(habit_id)]).any()
  except:
      print("VALUE ERROR GUYZZ ALWAYS PUT NUMERIC VALUE ")
      return
  if rows == True:
      with open ('habit.csv','r') as file:
        dat = csv.reader(file)
        row = list(dat)
        for i in range(1,len(row)):
         if row[i][0] == habit_id:
             del row[i]
             break
        for i in range(1,len(row)):
            if int(row[i][0]) > int(habit_id):
                row[i][0] = int(row[i][0]) - 1
      with open ('habit.csv','w',newline="") as f:
        write = csv.writer(f)
        write.writerows(row)
      with open('pause_resume.csv', 'r') as file: 
         DA = csv.reader(file)
         rew = list(DA)
         for i in range(len(rew)):
             if rew[i][0] == habit_id:
                 del rew[i]
                 break
         for i in range(1,len(rew)):
             if int(rew[i][0]) > int(habit_id):
                 rew[i][0] = int(rew[i][0]) - 1
      with open('pause_resume.csv', 'w', newline="") as file:
         write = csv.writer(file)
         write.writerows(rew)
  else:
      print("THERE IS NO VALID ID")
        
 

# --- MAIN PROGRAM ---
create_csv()  # Program start hote hi files check/create hongi

while True:
    title()
    print("------------------------")
    print("|    1. TICK TODAY     |")
    print("|    2. MANAGE HABIT   |")
    print("|    3. ANALYSIS       |")
    print("|    4. HISTORY        |")
    print("|    5. EXIT           |")
    print("------------------------")
    print("SELECT AN OPTION ACCORDING TO THEIR NUMBER")
    OPTION = input("SELECT FROM 1-5::: ")

    if OPTION == '1':
        while True:
            print("-------------------------------------------------------")
            print("|                 SELECT HABIT OPTION                 |")
            print("|               1. TICK TODAY                         |")
            print("|               2. RESUME / PAUSE                     |")
            print("|               3. DELETE HABIT                       |")
            print("|               4. EXIT                               |")
            print("-------------------------------------------------------")
            selected_option_1 = input("SELECT THE OPTION FROM 1-4::: ")

            if selected_option_1 == '4':
                break
            elif selected_option_1 == '1' or selected_option_1 == '2' or selected_option_1 =='3':
                pass
            else:
                print("INVALID OPTIONS")
                break
            read()
            print("-------------------------------------------------------")
            print("|                 SELECT HABIT ID                     |")
            print("-------------------------------------------------------")
            OPTION_OPTION = input("SELECT THE ID:: ")

            if selected_option_1 == '1':
                update_streak(OPTION_OPTION)
                save()
            elif selected_option_1 == '2':
                print("-------------------------")
                print("|       1.PAUSE         |")
                print("|       2.RESUME        |")
                print("-------------------------")
                inn = input("WHICH ONE:: ")
                if inn == '1':
                    pause(OPTION_OPTION)
                elif inn == '2':
                    resume(OPTION_OPTION)
                save()
            elif selected_option_1 == '3':
                delete(OPTION_OPTION)
                save()

            
            else:
                print("SORRY THIS OPTION IS NOT AVAILABLE")

    elif OPTION == '2':
        while True:
            read()
            print("-------------------------------------------------------")
            print("|                 SELECT HABIT OPTION                 |")
            print("|               1. ADD HABIT                          |")
            print("|               2. DELETE HABIT                       |")
            print("|               3. EXIT                               |")
            print("-------------------------------------------------------")
            selected_option_2 = input("SELECT THE OPTION FROM 1-3::: ")

            if selected_option_2 == '1':
                append()
                save()
            elif selected_option_2 == '2':
                read()
                print("-------------------------------------------------------")
                print("|                 SELECT HABIT ID                     |")
                print("-------------------------------------------------------")
                OPTION_OPTION = input("SELECT THE ID:: ")
                delete(OPTION_OPTION)
                save()
            elif selected_option_2 == '3':
                break
            else:
                print("SORRY THIS OPTION IS NOT AVAILABLE")

    elif OPTION == '3':
        bar()
 
    elif OPTION == '4':
        while True:
                print("-------------------------------------------------------")
                print("|              ANALYSIS                                |")
                print("|   1.ALL HABIT HISTORY RECORDS                        |")
                print("|   2.OLDEST TO NEWEST RECORDS ARE DISPLAYED HERE      |")
                print("|   3.NEWEST TO OLDEST RECORDS ARE DISPLAYED HERE      |")
                print("|   4.LONGEST STREAK TO SHORTEST STREAK                |")
                print("|   5.EXIT                                             |")
                print("-------------------------------------------------------")
                selected_option_4_1 = input("SELECT THE OPTION FROM 1-5::: ")
                if selected_option_4_1 == '1':
                    history_all()
                elif selected_option_4_1 == '2':
                     data = pad.read_csv('history_all.csv')
                     data = data.drop_duplicates(subset='HABIT ID' ,keep = 'last')
                     data = data.sort_values(by =['HABIT START DATE'],ascending = True)
                     print(data)
                elif selected_option_4_1 == '3':
                     data = pad.read_csv('history_all.csv')
                     data = data.drop_duplicates(subset='HABIT ID' ,keep = 'last')
                     data = data.sort_values(by = ['HABIT LAST DATE'],ascending = False)
                     print(data)
                elif selected_option_4_1 == '4':
                     data = pad.read_csv('history_all.csv')
                     data = data.drop_duplicates(subset='HABIT ID' ,keep = 'last')
                     data = data.sort_values(by =['STREAK'], ascending = False)
                     print(data)
                elif selected_option_4_1 == '5':
                    break
    elif OPTION == '5':
        break
    else:
        print("SORRY THIS OPTION IS NOT AVAILABLE")


