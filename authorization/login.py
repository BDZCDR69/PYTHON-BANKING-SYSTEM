import main.account as account 
import clearscreen
import mainmenuin
import authorization.sigup as sig_up
import loading
import time


def log_in():
    
    print("\n\t╔══════════════════════════════╗")
    print("\t║     🔐 KANEKI BANK LOGIN     ║")
    print("\t╚══════════════════════════════╝")

    while True: 
        login_username=(input("\t👤 Username       ➤ "))
        try:
            login_password=int(input("\t🔒 Password       ➤ "))
            login_pin=int(input("\t📌 Security PIN   ➤ "))
        except ValueError:
            print("PLEASE ENTER NUMBER ONLY......")
    
        while(True):
            if login_username in account.main_username: 
                index=account.main_username.index(login_username)
                if login_password==account.main_password[index]: 
                    if login_pin==account.main_pin[index]:
                        clearscreen.clear_screen()
                        print("\t\tACESS GRANTED:\n\t\tRedirecting to Mainmenu:-");
                        time.sleep(1)
                        mainmenuin.mainmenuin()
                    else:
                        print("\n\tYOU HAVE ENTERED WRONG PIN\n\t\tPLEASE TRY AGIN")
                        break
                else:
                    print("\n\tYOU HAVE ENTERED WRONG PASSWORD\n\t\tPLEASE TRY AGIN")
                    break
            else:
                print("\n\tYOU HAVE ENTERED WRONG USERNAME\n\t\tPLEASE TRY AGIN")
            break

    
        
        test=input("\n\t\tDONT HAVE ACCOUNT\n\t\tCREATE A NEW ONE\n\t\tPRESS -:N:- TO CREATE ACCOUNT \n")
        clearscreen.clear_screen()
        if  test=="N" or test=="n":
            clearscreen.clear_screen()
            print("\n\t\tPLEASE WAIT SENDING YOU TO SIGUP PAGE.......")
            time.sleep(2)
            loading.loading_bar(20)
            clearscreen.clear_screen()
            sig_up.sig_up()
        input("PRESS ENTER TO RETRY:-\n")
