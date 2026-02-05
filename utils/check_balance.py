import main.account as account
import clearscreen

def check_b():
    clearscreen.clear_screen()
    print("\n🧾==============================🧾")
    print("        CHECK BALANCE")
    print("🧾==============================🧾")
    in_pin = int(input("🔐 ENTER THE PIN = "))
    
    while True:
        if in_pin in account.main_pin:
            print("✅ PIN Verified. Access Granted.")
            in_balance=account.main_total_amount[1]
            print(f"THE BALANCE IS💰=₹{in_balance}")
            print("🧾==============================🧾\n")
            break

        else:
            print("❌ Wrong PIN.")
            


