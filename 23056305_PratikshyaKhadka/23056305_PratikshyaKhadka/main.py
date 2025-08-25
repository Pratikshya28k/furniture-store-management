# 7. Main Program Loop

print("*****************************************************************************")
print('                           BRJ Furniture Store                                ')
print('                          Welcome to the shop!! (:                           ')
print("*****************************************************************************")
print("*****************************************************************************")

import read
import operation
import write


def main():
    """
    Main function to handle user interactions and operations.
    """
    stock_filename = "stock.txt"
    
    # Try to read the stock file
    try:
        stock_dict = read.read_stock_file(stock_filename)
    except FileNotFoundError:
        print("Error: Stock file not found. Please ensure the file exists and try again.")
        return
    except Exception as e:
        print("An error occurred while reading the stock file: ", str(e))
        return
    
    # Main loop to handle user choices
    while True:
        # Display menu options
        print("-------------------------------------------------------------------------------------------")
        print("Options:")
        print("1. Sell items to customer")
        print("2. Purchase from manufacturer")
        print("3. Exit")
        print("-------------------------------------------------------------------------------------------")
        
        # Getting the users choice
        try:
            user_choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        
        # Handleling the users choices
        if user_choice == 1:
            # Selling items to the customer
            try:
                operation.sell_furniture(stock_dict)
            except Exception as e:
                print("An error occurred while selling furniture: ", str(e))
        elif user_choice == 2:
            # Purchasing from the manufacturer
            try:
                operation.purchase_furniture(stock_dict)
            except Exception as e:
                print("An error occurred while purchasing furniture: ", str(e))
        elif user_choice == 3:
            # Exit and write to stock file
            try:
                write.write_stock_file(stock_filename, stock_dict)
            except Exception as e:
                print("An error occurred while writing to the stock file: ", str(e))
            print("*****************************************************************************")
            print("           Thank you for the visit hope to see you again soon!!!!!               ")
            print("*****************************************************************************")
            break
        else:               #if integer is given except 1-3
            print("Invalid choice. Please enter a number between 1 and 3.")
            continue


# Call the main function
main()
