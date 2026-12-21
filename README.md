# Python_project
-------------------------CONTACT BOOK--------------------------

The records of the contact book is stored in the text file ""contact.txt"".The below functions helps the records from the file easily accessable.

This Program includes 5 main functions which performs different tasks.
main functions:
   
    1.main()
    2.list_and_birthdays(today_str)
    3.add_contact()
    4.find_contact()
    5.update()

1.main()
        This is the main executive function , the landing part of the program. It then navigates to different functions according to the users choice. It iterates continuously until the user want it to stop.

2.list_and_birthdays(today_str)
        This is the function that highlights the record and displays the record that the user is searching for from the text file. It also displays the upcoming birthday in the contact for the user reference.

3.add_contacts()
        This function has two sub functions:
            1.mobile()
            2.email_id()
        This function mainly stores the records in the text file contact.txt. It checks the user input carefully and allows it to be stored in the same format of the text file.
        
        1.mobile()
            It checks the given mobile number is digit,starts with 6,7,8 or 9 and length is 10 . If it satisfies the condition it returns the value to the mobile number.
        2.email_id()
            It checks whethere the given email id has @ in it and followed by . in the id and return it to the email variable in the function in add_contact function.

4.find_contact()
        This function helps us to find the record from the text file, by asking the method to find the record by knowing a part of it.

5.update()
        This function helps the user to delete or modify the contents in the file. It has two sub functions .
        1.delete()
        2.modify()
        
        1.delete()
            This function helps the user to delete the unwanted record by confirming the deletion.
        2.modify()
            This function helps the user to modify the wanted data, by confriming the changes.

This is the brief functionality of the program.
# Python_Project
