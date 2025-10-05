def instructions():
    '''Displays instructions to the user about how the program works'''
    print('''  
  Instructions:
- Thank you for viewing the instructions to use this program to its full capabilities
- This program allows you to convert between three types of units as of version 1.0: Distance, Time and Mass.
- First, you should select which type of unit you want to convert from and to. The valid list is written in the line above.
- Once selected, it will direct you to the relevant dictionaries, which will contain the instructions for that specific dictionary
  (As this program is still in version 1.0, the instructions may be quite vague, feedback is appreciated.)
    ''')

def main():
    view_instructions = input("Would you like to view the instructions? (y/n): ")
    if view_instructions.lower() == 'y':
        instructions()

main()
