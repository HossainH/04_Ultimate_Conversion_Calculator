# statement_generator.py

def statement_generator(statement, decoration):
    '''Prints a decorated heading with the statement in the middle and decorations on both sides'''
    print(f"\n{decoration * 5} {statement} {decoration * 5}")

def main():
    statement = input("Enter your statement: ")  # User inputs the statement
    decoration = input("Enter the decoration character: ")  # User inputs the decoration character
    statement_generator(statement, decoration)

main()
