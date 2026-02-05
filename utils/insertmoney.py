import main.account as account
import loading
import clearscreen

def insert_m():
    while True:
        clearscreen.clear_screen()
        print("\n" + "\t" * 2 + "💰 WELCOME TO KANEKI BANK - DEPOSIT PORTAL 💰")
        print("\t" * 2 + "═════════════════════════════════════════════\n")

        try:
            check = int(input("🔑 Enter Your Password       ➤ "))
        except ValueError:
            print("\n❌ Please enter your password in **numbers only**.\n")
            continue

        if check in account.main_password:
            temp_index = account.main_password.index(check)

            # ✅ Index safety check
            if temp_index >= len(account.main_total_amount):
                print("\n❌ Error: Account balance data not found.")
                input("\n🔁 Press ENTER to return to Main Menu.")
                break

            print("\n🔁 Identity Verified. Redirecting to Deposit Page...")
            loading.loading_bar(20)
            clearscreen.clear_screen()

            try:
                temp_acc = int(input("💳 Enter Your Account Number ➤ "))
            except ValueError:
                print("\n❌ Please enter a valid account number.\n")
                continue

            if temp_acc == account.main_account_number[temp_index]:
                try:
                    temp_pin = int(input("📌 Enter Your PIN Code        ➤ "))
                except ValueError:
                    print("\n❌ Please enter a valid PIN code.\n")
                    continue

                if temp_pin == account.main_pin[temp_index]:
                    try:
                        temp_insert = int(input("💵 Amount to Deposit (₹)      ➤ "))
                    except ValueError:
                        print("\n❌ Please enter a valid amount.\n")
                        continue

                    if temp_insert > 100000:
                        print("\n⚠️  Please enter an amount **under ₹1,00,000**.")
                    else:
                        account.main_total_amount[temp_index] += temp_insert
                        print("\n✅ Deposit Successful!")
                        print(f"💳 Account Number: {account.main_account_number[temp_index]}")
                        print(f"💰 New Balance    : ₹{account.main_total_amount[temp_index]}")
                else:
                    print("\n❌ Incorrect PIN.")
            else:
                print("\n❌ Incorrect Account Number.")

        else:
            print("\n❌ Password not found.")

        input("\n🔁 Press ENTER to return to Main Menu.")
        break
