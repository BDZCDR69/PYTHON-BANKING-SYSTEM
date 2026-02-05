import pyfiglet
import utils.check_balance as check_balance
import clearscreen
import utils.transfermoney as tans_money
import utils.insertmoney as ins_m
import utils.getreceipt as get_re
import authorization.login as log



def insert_money():
    print("💰 Insert Money feature (coming soon)")

def get_receipt():
    print("🧾 Get Receipt feature (coming soon)")

def invalid_choice():
    print("❌ Invalid choice! Please select a valid option.")


def mainmenuin():
    while True:
        clearscreen.clear_screen()
        print("\n💳==============================💳")
        print("         PYTHON BANK MENU        ")
        print("💳==============================💳")
        print("1. 💰 Check Balance")
        print("2. 📤 Send Money")
        print("3. 📥 Insert Money")
        print("4. 🧾 Get Receipt")
        print("5. 🚪 Exit")
        print("===============================💳")

        try:
            choice= int(input("ENTER THE NUMBER IN FRONT OF OPTION TO CHOOSE:-"))
        except ValueError:
            print("PLEASE PRESS THE RESPECTIVE NUMBER")
            input("Press Enter to continue...")
            continue
            
        if choice == 1 :
            check_balance.check_b()
        elif choice == 2:
            tans_money.trans_m()
        elif choice == 3:
            ins_m.insert_m()
        elif choice == 4:
            get_re.get_r()  
        elif choice==5:
            print("THANK YOU FOR USING KANEKI BANK")
            clearscreen.clear_screen()
            log.log_in()
            

        input("PRESS ENTER TO RETURN TO MENU")

    

