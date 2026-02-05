import pyfiglet
import loading
from authorization.login import log_in
from authorization.sigup import sig_up
import clearscreen



def main_screen():
    header_text = pyfiglet.figlet_format("KANEKI BANK")
    print(header_text)
    print("\t" + "=" * 50)
    print("\t       🏦 WELCOME TO KANEKI BANK SYSTEM 🏦")
    print("\t" + "=" * 50)
    input("\t\t-PRESS ANY KEY TO CONTINUE-")
    
   

    clearscreen.clear_screen()  
    print("\n\t\tINITIATED ENTERING PROGRAM")
    print("\n" + "\t" * 2 + "🔄 Loading, please wait...\n")

    loading.loading_bar(30)
    clearscreen.clear_screen()
    print("\n\t💠 [1] LOG IN")
    print("\t💠 [2] SIGN UP")
    try:
        check = int(input("\n\t🔽 Please enter your choice (1 or 2): "))
    except ValueError:
        print("\n\t⚠️ Invalid input! Please enter 1 or 2.")
        return


    clearscreen.clear_screen()

    if check==1 :
        clearscreen.clear_screen()
        print("\n\t" + "="*40)
        print("\t     🔐 LOGIN ACCESS INITIATED")
        print("\t     Please wait, loading secure vault...")
        print("\t" + "="*40 + "\n")
        
        loading.loading_bar(30)
        clearscreen.clear_screen()
        log_in()
        

    elif check==2:
        clearscreen.clear_screen()
        print("\n\t" + "="*40)
        print("\t     🔐 SIGUP ACCESS INITIATED")
        print("\t     Please wait, loading secure vault...")
        print("\t" + "="*40 + "\n")

        loading.loading_bar(30)
        clearscreen.clear_screen()
        sig_up()
      
main_screen()
        



