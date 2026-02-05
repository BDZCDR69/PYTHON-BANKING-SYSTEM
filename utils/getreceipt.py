import main.account as account
import clearscreen

def get_r():
    while True:
        clearscreen.clear_screen()
        try:
            check_password = int(input("🔐 Enter Your Password ➤ "))
            if check_password in account.main_password:
                temp_index = account.main_password.index(check_password)
            else:
                print("❌ Incorrect password. Please try again.")
                continue
        except ValueError:
            print("⚠️ Please enter numbers only.")
            continue

        # Check if index exists in other lists
        if temp_index >= len(account.main_total_amount):
            print("❌ Error: Account balance data not found.")
            break

        # ✅ Now it's safe to print
        print("\n\t┌" + "─" * 32 + "┐")
        print("\t│       🏦 PYTHON BANK LTD.      │")
        print("\t│        TRANSACTION RECEIPT     │")
        print("\t├" + "─" * 32 + "┤")
        print(f"\t│ Username       : {account.main_username[temp_index]:<15}│")
        print(f"\t│ Account No.    : {account.main_account_number[temp_index]:<15}│")
        print(f"\t│ Current Balance: ₹{account.main_total_amount[temp_index]:<12}│")
        print("\t├" + "─" * 32 + "┤")
        print("\t│ Thank you for banking with us  │")
        print("\t│  Have a great day ahead! ☀️   │")
        print("\t└" + "─" * 32 + "┘")

        input("\n🔁 Press ENTER to return.")
        break
