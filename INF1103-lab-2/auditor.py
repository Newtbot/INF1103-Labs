# This week, you will build the "Smart Inventory Auditor". This application mimics a real-
# world system where an operator processes daily stock deliveries. Your task is to ensure the
# system is robust, handles "dirty" user data without crashing, and respects business rules.

# 1. The Scenario
# A store manager needs to process a stream of daily deliveries. Staff often make errors
# (entering text instead of numbers, negative values, or exceeding storage capacity).

# Your job is to build the software that audits these entries in real-time.

# Requirements
# In your IDE, create a new file named auditor.py Your program must:
# 1. Initialize the inventory to zero in the start
# 2. Run in a continuous loop asking user to enter a stock quantity, until the user
# types quit. (Think of which loop might be helpful here: for or while)
# 3. Accept stock values as integers.
# 4. Handle invalid input: If the user enters a string (e.g., "ten"), reject it, print an
# error, and move to the next iteration. (Hint: use.isdigit()).
# 5. Enforce business rules: Reject negative numbers.
# 6. Manage State: Keep a running total of the inventory.
# 7. Trigger Overstock Alert: If the total inventory exceeds 500 units, print an
# alert and break the loop immediately. (keep in mind of the conditional flow we
# discussed this week: if, elif and else)
# 8. Reporting: When the user types quit, print the Total Units Processed and the
# Number of Failed/Rejected Entries.

#input must be validated as int and against negative values or exceed storage capacity which is 500
#real time input. we should use while true instead of for loop.
#set inventory as 0
#keep track of fail entries 
#when we run quit command. generate a total numbers processed and fail entry 

total_inventory = 0
errors = 0 
total_processed_inventory = 0

#check if stock is integer and negative value 
def check_user_input(user_input):
    #isdigit only returns True for digits 
    #returns false for negative 
    #we should check for whether its digit or negative value
    return user_input.strip().isdigit()



while True: 
    # 1. Initialize the inventory to zero in the start
    user_input = input("Please enter stock value: or type `quit` to kill the program: ")
    if (user_input).lower() == "quit":
        print("Program quit!")
        print("Number of Failed/Rejected Entries: ", errors)
        #need to print total processed
        print("Total Units Processed Inventory: " , total_processed_inventory)
        break
    #logic of my operations
    elif (check_user_input(user_input)):
        stock_value = int(user_input)
        #add valid user input into total_inventory 
        total_inventory+=stock_value
        print("Total inventory: " ,total_inventory)
        #add valid user input into total_processed_inventory
        total_processed_inventory+=stock_value

        # 7. Trigger Overstock Alert: If the total inventory exceeds 500 units, print an
        # alert and break the loop immediately. (keep in mind of the conditional flow we
        # discussed this week: if, elif and else)
        if (total_inventory > 500):
            print("My total inventory has exceeded capacity!!!")
            break

    else: 
        print("Please enter a valid integer. Eg. `1` ")
        errors+=1



    

        

        

