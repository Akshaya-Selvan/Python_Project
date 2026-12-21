#Name:Akshaya S
#Reg.No:7376261CS119
#Project_Title:CONTACT BOOK

def add_contact():
    no_of_rec=int(input("Enter no. of contacts to be added:"))
    for i in range(no_of_rec):
        name=input("Enter the name:").strip()
        while name=="" or "|" in name:
            print("Invalid Name!")
            name=input("Enter the name:").strip()
        mobile_no=mobile()
        email=email_id()
        group=input("Enter group (Family,Friends,College,Work):").strip()
        while group.lower() not in ("family", "friends", "college", "work"):
            print("Invalid Group!")
            group=input("Enter group:").strip()
        birthday=input("Enter birthday (DD-MM):").strip()
        while True:
            s=birthday.split("-")
            if len(s)==2 and s[0].isdigit() and s[1].isdigit():
                d=int(s[0])
                m=int(s[1])
                days=[31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                if m>=1 and m<=12 and d>=1 and d<=days[m-1]:
                    birthday=str(d)+"-"+str(m)
                    break
            print("Invalid Birthday!")
            birthday=input("Enter birthday (DD-MM):").strip()
        c="|".join([name, mobile_no, email, group.capitalize(), birthday]) + "\n"
        with open("contacts.txt", "a") as f:
            f.write(c)
        print("\nContact added successfully!")

def mobile(oldnum=""):
    print("Valid Mobile Number:")
    print("1. Number must be in 10 digits")
    print("2. Number should start with 6, 7, 8 or 9")
    while True:
        num=input("Enter Mobile Number: ").strip()
        if num.isdigit() and len(num)==10 and num[0] in ("6", "7", "8", "9"):
            h=0
            try:
                with open("contacts.txt", "r") as f1:
                    a=f1.readlines()
                    for lines in a:
                        s=lines.strip().split("|")
                        if len(s)==5 and s[1]==num and num!=oldnum:
                            h=1
            except FileNotFoundError:
                pass
            if h==0:
                return num
            print("Mobile Number exists! Try again.")
        else:
            print("Invalid Mobile Number! Try again.")

def email_id():
    print("Valid Email Id:")
    print("Input should have @ then . in the Email Id")
    while True:
        mail=input("Enter Email Id:").strip()
        if mail.count("@")==1 and "." in mail.split("@")[1] and " " not in mail and "|" not in mail:
            return mail
        print("Invalid Email Id! Try again.")



def find_contact():
    try:
        with open("contacts.txt", "r") as f:
            lines=f.readlines()
    except FileNotFoundError:
        print("No contacts file found!")
        return
    while True:
        print("\nChoose the way to Search:")
        print("1. Name")
        print("2. Mobile Number")
        print("3. Group")
        print("4. Birthday")
        print("5. Exit")
        try:
            n=int(input("Enter the choice (1-5): "))
        except ValueError:
            print("Invalid choice!")
            continue
        if n==1:
            i=0
            name=input("Enter Name: ").strip()
            for line in lines:
                s=line.strip().split("|")
                if len(s)==5 and name.lower() in s[0].lower():
                    i = 1
                    print(line.strip())
            if i==0:
                print("Record Not Found!")
        elif n==2:
            i=0
            num=input("Enter Mobile Number: ").strip()
            for line in lines:
                s=line.strip().split("|")
                if len(s)==5 and num in s[1]:
                    i=1
                    print(line.strip())
            if i==0:
                print("Record Not Found!")
        elif n==3:
            i=0
            grp=input("Enter Group: ").strip()
            for line in lines:
                s=line.strip().split("|")
                if len(s)==5 and grp.lower() in s[3].lower():
                    i=1
                    print(line.strip())
            if i==0:
                print("Record Not Found!")
        elif n==4:
            i=0
            date=input("Enter Birthday (DD-MM): ").strip()
            for line in lines:
                s=line.strip().split("|")
                if len(s)==5 and date==s[4]:
                    i=1
                    print(line.strip())
            if i==0:
                print("Record Not Found!")
        elif n==5:
            break
        else:
            print("Invalid choice! Enter 1-5")



def update():
    while True:
        print("\nOptions:")
        print("1. Delete")
        print("2. Modify")
        print("3. Exit")
        try:
            n=int(input("Enter the choice (1-3): "))
        except ValueError:
            print("Invalid choice!")
            continue
        if n==1:
            print(delete())
        elif n==2:
            print(modify())
        elif n==3:
            break
        else:
            print("Invalid choice! Enter 1-3.")

def delete():
    name=input("Enter name: ").strip()
    num=input("Enter number: ").strip()
    i=0
    updated_lines=[]
    try:
        with open("contacts.txt", "r") as f:
            for line in f:
                s=line.strip().split("|")
                if len(s)==5 and s[0].lower()==name.lower() and s[1]==num:
                    c=input("Are you sure of deleting the contact (y/n): ")
                    if c.lower()=="y":
                        i=1
                        continue
                updated_lines.append(line)
    except FileNotFoundError:
        return "No contacts file found!"
    if i==1:
        with open("contacts.txt", "w") as f:
            f.writelines(updated_lines)
        return "Contact was Deleted Successfully!"
    return "No Contact was Deleted!"

def modify():
    num=input("Enter number: ").strip()
    i=0
    updated_lines=[]
    print("To change:")
    print("1.Name")
    print("2.Mobile Number")
    print("3.Email Id")
    print("4.Group")
    print("5.Birthday")
    nm=int(input("Enter the choice(1-5):"))
    try:
        with open("contacts.txt", "r") as f:
            lines=f.readlines()
        for line in lines:
            s=line.strip().split("|")
            if len(s)==5 and s[1]==num:
                if nm==1:
                    c=input("Are you sure of updating the contact (y/n): ")
                    if c.lower()=="y":
                        new_name=input("Enter new name: ").strip()
                        while new_name=="" or "|" in new_name:
                                print("Invalid Name!")
                                new_name=input("Enter the name:").strip()
                        new_mobile=s[1]
                        new_email=s[2]
                        new_group=s[3]
                        new_bday=s[4]
                        updated_lines.append("|".join([new_name, new_mobile, new_email, new_group.capitalize(), new_bday]) + "\n")
                        i=1
                        continue
                if nm==2:
                    c=input("Are you sure of updating the contact (y/n): ")
                    if c.lower()=="y":
                        new_name=s[0]
                        new_mobile=mobile()
                        new_email=s[2]
                        new_group=s[3]
                        new_bday=s[4]
                        updated_lines.append("|".join([new_name, new_mobile, new_email, new_group.capitalize(), new_bday]) + "\n")
                        i=1
                        continue
                if nm==3:
                    c=input("Are you sure of updating the contact (y/n): ")
                    if c.lower()=="y":
                        new_name=s[0]
                        new_mobile=s[1]
                        new_email=email_id()
                        new_group=s[3]
                        new_bday=s[4]
                        updated_lines.append("|".join([new_name, new_mobile, new_email, new_group.capitalize(), new_bday]) + "\n")
                        i=1
                        continue
                if nm==4:
                    c=input("Are you sure of updating the contact (y/n): ")
                    if c.lower()=="y":
                        new_name=s[0]
                        new_mobile=s[1]
                        new_email=s[2]
                        new_group=input("Enter group (Family,Friends,College,Work):").strip()
                        while new_group.lower() not in ("family", "friends", "college", "work"):
                            print("Invalid Group!")
                            new_group=input("Enter group:").strip()
                        new_bday=s[4]
                        updated_lines.append("|".join([new_name, new_mobile, new_email, new_group.capitalize(), new_bday]) + "\n")
                        i=1
                        continue
                if nm==5:
                    c=input("Are you sure of updating the contact (y/n): ")
                    if c.lower()=="y":
                        new_name=s[0]
                        new_mobile=s[1]
                        new_email=s[2]
                        new_group=s[3]
                        new_bday=input("Enter birthday (DD-MM):").strip()
                        while True:
                            s=new_bday.split("-")
                            if len(s)==2 and s[0].isdigit() and s[1].isdigit():
                                d=int(s[0])
                                m=int(s[1])
                                days=[31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                                if m>=1 and m<=12 and d>=1 and d<=days[m-1]:
                                    new_bday=str(d)+"-"+str(m)
                                    break
                            print("Invalid Birthday!")
                            new_bday=input("Enter birthday (DD-MM):").strip()
                    updated_lines.append("|".join([new_name, new_mobile, new_email, new_group.capitalize(), new_bday]) + "\n")
                    i=1
                    continue
                else:
                    pass
            updated_lines.append(line)
    except FileNotFoundError:
        return "No contacts file found!"
    if i==1:
        with open("contacts.txt", "w") as f:
            f.writelines(updated_lines)
        return "Contact was Updated Successfully!"
    return "No Contact was Updated!"

def list_and_birthdays(today_str):
    records=[]
    try:
        with open("contacts.txt", "r") as f:
            lines=f.readlines()
            for line in lines:
                s=line.strip().split("|")
                if len(s)==5:
                    records.append(s)
    except FileNotFoundError:
        print("No contacts file found!")
        return
    if not records:
        print("No contacts to display!")
        return
    records.sort()
    current_letter=input("Enter Letter to be Searched:") 
    i=0
    for rec in records:
        first=rec[0][0].upper()
        if first==current_letter.upper():
            i=1
            print(f"--- {current_letter} ---")
            print(f"{rec[0]:<15}{rec[1]:<13}{rec[3]}")
    if i==0:
        print("Record not found!")
    td, tm, ty = [int(x) for x in today_str.split("-")]
    days=[31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if ty%400==0 or (ty%4==0 and ty%100!=0):
        days[1]=29
    today_doy=td
    for i in range(tm - 1):
        today_doy+=days[i]
    upcoming=[]
    for rec in records:
        bd, bm=[int(x) for x in rec[4].split("-")]
        if bm==2 and bd==29 and days[1]==28:
            bd=28
        bday_doy=bd
        for i in range(bm-1):
            bday_doy+=days[i]
        if bday_doy>=today_doy:
            diff=bday_doy - today_doy
        else:
            year_len=365
            if days[1]==29:
                year_len=366
            diff=year_len-today_doy+bday_doy
        if diff<=30:
            upcoming.append([diff, rec])
    print(f"\nUpcoming birthdays (from {today_str}):")
    if not upcoming:
        print("No upcoming birthdays in the next 30 days.")
    else:
        upcoming.sort()
        for diff, rec in upcoming:
            print(f"{rec[0]:<15}{rec[4]:<8}in {diff} days")


def main():
    while True:
        print("\nOptions:")
        print("1. Display Contacts")
        print("2. Add Contacts")
        print("3. Find Contacts")
        print("4. Update Contacts")
        print("5. Exit")
        try:
            n=int(input("Enter the choice (1-5): "))
        except ValueError:
            print("Enter a valid number!")
            continue
        if n==1:
            list_and_birthdays(today_str)
        elif n==2:
            add_contact()
        elif n==3:
            find_contact()
        elif n==4:
            update()
        elif n==5:
            print("Thank you!")
            break
        else:
            print("Enter a Valid Option")
while True:
    today_str=input("Enter today's date (DD-MM-YYYY): ").strip()
    s=today_str.split("-")
    if len(s)==3 and s[0].isdigit() and s[1].isdigit() and s[2].isdigit():
        d=int(s[0])
        m=int(s[1])
        y=int(s[2])
        days=[31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if y%400==0 or (y%4==0 and y%100!=0):
            days[1]=29

        if m>=1 and m<=12 and d>=1 and d<=days[m-1] and y>0:
            today_str=str(d)+"-"+str(m)+"-"+str(y)
            break
    print("Invalid date! Try again.")
main()
