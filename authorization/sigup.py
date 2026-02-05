import main.account as account 
import loading 
import authorization.login as login
import clearscreen
import time

def sig_up():
    
    print("\n" + "\t" * 2 + "╔═════════════════════════════════════╗")
    print("\t" * 2 + "║    📝 CREATE A NEW KANEKI ACCOUNT   ║")
    print("\t" * 2 + "╚═════════════════════════════════════╝\n")
    username_sigup=input("👤  Choose a Username        ➤ ")
    try:

        password_sigup=int(input("🔒  Create a Secure Password ➤ "))
        account_no_sigup=int(input("💳  Enter Account Number     ➤ "))
        account_pin=int(input("📌  Set a 4-digit PIN Code   ➤ "))
    except ValueError:
        print("\n❌ Invalid input. Please use only numbers for Password , account number and PIN.")

    account.main_username.append(username_sigup)
    account.main_password.append(password_sigup)
    account.main_account_number.append(account_no_sigup)
    account.main_pin.append(account_pin)
    account.main_total_amount.append(0)
    
    print("\n\t✅ Account Created Successfully!\n")
    print("\t🔁 Redirecting you to login portal...\n")
    time.sleep(1)
    loading.loading_bar(25)
    clearscreen.clear_screen()
    login.log_in()  