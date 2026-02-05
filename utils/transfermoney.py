import main.account as account
import loading
import clearscreen
import time

def trans_m():
    while True:
        clearscreen.clear_screen()
        print("\n" + "\t" * 2 + "💸 KANEKI BANK - TRANSFER MONEY")
        print("\t" * 2 + "═══════════════════════════════\n")


        
        try:
            my_pin = int(input("📌 Enter Your PIN Code         ➤ "))
        except ValueError:
            print("\n❌ Please enter a valid PIN.\n")
            continue

        if my_pin in account.main_pin:
            try:
                receiver_account = int(input("💳 Receiver's Account Number   ➤ "))
                transfer_amount  = int(input("💰 Amount to Transfer (₹)      ➤ "))
                sender_account   = int(input("🏦 Your Account Number         ➤ "))
            except ValueError:
                print("\n❌ Please enter numbers only.\n")
                continue

            try:
                sender_index = account.main_account_number.index(sender_account)
            except ValueError:
                print("\n❌ Account number not found.\n")
                continue

            input("\n⚠️  Are you sure you want to continue? Press ENTER to confirm...")

            if transfer_amount > account.main_total_amount[sender_index]:
                print("\n❌ Not enough balance in your account.")
            else:
                account.main_total_amount[sender_index] -= transfer_amount
                print("\n🔄 Processing your transaction...")
                time.sleep(1)
                loading.loading_bar(30)
                
                print("\n✅ Transfer Successful!")
                print(f"💳 To: {receiver_account}")
                print(f"💸 Amount Sent: ₹{transfer_amount}")
                print(f"💰 Remaining Balance: ₹{account.main_total_amount[sender_index]}")

        input("\n🔁 Press ENTER to return to Main Menu.")
        break
