# Project name: AdvAppDevLab1.py
# Date: 9/22/2026
# Course: IT3883/W01
#Student Name: Bella Schueler
#Assignment Number: Lab 1
# Purpose: This program is a simple menu-driven application that allows the user to append data to 
# an input buffer, clear the buffer, display the buffer, or exit the program. 
# The program uses a while loop to continuously display the menu until the user chooses to exit.
#
#Resources: W3Schools was referenced for help with a memory jog on running inputs and string concatenation.

def menuPrint():
    #this will display the menu options to the user
    print("\n **** Menu ****")
    print("1. Append Data to Input Buffer")
    print("2. Clear the Input Buffer")
    print("3. Display the Input Buffer")
    print("4. Exit the Program")

def main():
    #the input buffer will hold what text the user wants to store
    inputBuffer = ""

    #keep running will control the main loop of the program
    keepRunning = True

    while keepRunning:
        #display the menu to the user
        menuPrint()

        #get the user's choice
        choice = input("Enter your choice (1-4): ")

        #process the user's choice
        if choice == "1":
            #appends the data to the input buffer
            data = input("Enter data to append: ")
            inputBuffer += data
            print("Data appended to input buffer.")

        elif choice == "2":
            #clears the input buffer
            inputBuffer = ""
            print("Input buffer cleared.")

        elif choice == "3":
            #displays the input buffer
            print("Input Buffer:", inputBuffer)

        elif choice == "4":
            #exits the program
            keepRunning = False
            print("Exiting the program. Goodbye!")

        else:
            #This will handle invalid choices
            print("Invalid choice. Please try again.")


#Entry point check for the program. It ensures that main() will only run if the file is executed directly.
if __name__ == "__main__":
    main()