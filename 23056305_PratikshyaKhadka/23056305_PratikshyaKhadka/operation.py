# 3. Display Available Furniture
from datetime import datetime
import write

# Function to display available furniture
def display_furniture(stock_dict):
    print("-------------------------------------------------------------------------------------------------------------------------")
    print("ID \tManufacturer \t\t\tProduct Name \tQuantity \tPrice")
    print("-------------------------------------------------------------------------------------------------------------------------")
# Iterate over each item in the stock dictionary
    for item_id, item in stock_dict.items():
       print(str(item_id) + "\t" + item['Manufacturer'][:25] + " " * (25 - len(item['Manufacturer'][:25])) + "\t" + item['Product Name'] + "\t" + str(item['Quantity']) + "\t\t$" + str(item['Price']))
    print("-------------------------------------------------------------------------------------------------------------------------")

# 4. Generate Invoice

# Function to generate an invoice for a sale
def print_generate_invoice_sale(customer_name, phone_number, purchased_items, shipping_cost):
    # Get the current date and time
    today_date_and_time = datetime.now()
    # Calculate the total cost
    total = sum(item['Total Price'] for item in purchased_items)
    # Calculate the VAT
    vat = total * 0.13
    # Calculate the grand total
    grand_total = total + vat + shipping_cost

    # Generate a unique invoice number
    year = str(datetime.now().year)
    month = str(datetime.now().month)
    day = str(datetime.now().day)
    hour = str(datetime.now().hour)
    minute = str(datetime.now().minute)
    second = str(datetime.now().second)

    unique = year+month+day+hour+minute+second


    # Print the invoice header
    print("\n")
    print("\t\t\t BRJ Furniture Shop Bill\n")
    print("\t\t Sitapaila, Kathmandu | Phone No: 9849122255\n")
    print("-------------------------------------------------------------------------\n")
    print("Furniture Details:\n")
    print("-------------------------------------------------------------------------\n")
    print("Invoice Number: " + unique + "\n")
    print("Name of the Customer: " + customer_name + "\n")
    print("Contact number: " + phone_number + "\n")
    print("Date and time of purchase: " + str(today_date_and_time) + "\n")
    print("-------------------------------------------------------------------------\n")
    print("Purchase Details:\n")
    print("------------------------------------------------------------------------------------------------------------------\n")
    print("ID \tItem Brand \t\t\tItem Name \tQuantity \tPrice \t\tTotal\n")
    print("------------------------------------------------------------------------------------------------------------------\n")
    # Print the purchase details
    for item in purchased_items:
        print(str(item['ID']) + "\t" + item['Manufacturer'][:25] + (" " * (25 - len(item['Manufacturer'][:25]))) + "\t" + item['Product Name'] + "\t" + str(item['Quantity']) + "\t\t$" + str(item['Price']) + "\t\t$" + str(item['Total Price']) + "\n")
    # Print the totals
    print("------------------------------------------------------------------------------------------------------------------\n")
    print("Total Amount: $" + str(total) + "\n")
    print("13% VAT: $" + str(vat) + "\n")

    print("Shipping Cost: $" + str(shipping_cost) + "\n")
    print("------------------------------------------------------------------------------------------------------------------\n")
    print("Grand Total: $" + str(grand_total) + "\n")

# Function to generate an invoice for a purchase
def print_generate_invoice_purchase(employee_name, phone_number, purchased_items):
    # Get the current date and time
    today_date_and_time = datetime.now()
    # Calculate the total cost
    total = sum(item['Total Price'] for item in purchased_items)
    # Calculate the VAT
    vat = total * 0.13
    # Calculate the grand total
    grand_total = total + vat

    # Generate a unique invoice number
    year = str(datetime.now().year)
    month = str(datetime.now().month)
    day = str(datetime.now().day)
    hour = str(datetime.now().hour)
    minute = str(datetime.now().minute)
    second = str(datetime.now().second)

    unique = year+month+day+hour+minute+second
   


    invoice_name = employee_name + "_" + phone_number + year + month + day + hour + minute + second
    # Print the invoice header
    print("\n")
    print("\t\t\t BRJ Furniture Shop Bill\n")
    print("\t\t Sitapaila, Kathmandu | Phone No: 9842228777\n")
    print("-------------------------------------------------------------------------\n")
    print("Furniture Details:\n")
    print("-------------------------------------------------------------------------\n")
    print("Invoice Number: " + unique + "\n")
    print("Name of the Employee: " + employee_name + "\n")
    print("Contact number: " + phone_number + "\n")
    print("Date and time of purchase: " + str(today_date_and_time) + "\n")
    print("-------------------------------------------------------------------------\n")
    print("Purchase Details:\n")
    print("------------------------------------------------------------------------------------------------------------------\n")
    print("ID \tItem Brand \t\t\tItem Name \tQuantity \tPrice \t\tTotal\n")
    print("------------------------------------------------------------------------------------------------------------------\n")
    for item in purchased_items:
        print(str(item['ID']) + "\t" + item['Manufacturer'][:25] + " " * (25 - len(item['Manufacturer'][:25])) + "\t" + item['Product Name'] + "\t" + str(item['Quantity']) + "\t\t$" + str(item['Price']) + "\t\t$" + str(item['Total Price']) + "\n")

    print("------------------------------------------------------------------------------------------------------------------\n")
    print("Total Amount: $" + str(total) + "\n")
    print("13% VAT: $" + str(vat) + "\n")

    print("------------------------------------------------------------------------------------------------------------------\n")
    print("Grand Total: $" + str(grand_total) + "\n")


# 5. Operations: Sell Furniture
def sell_furniture(stock_dict):
    """
    This function allows a customer to sell furniture.
   
    Parameters:
    stock_dict (dict): A dictionary containing the available furniture stock.
   
    Returns:
    None
    """
    try:
        # Display the available furniture
        display_furniture(stock_dict)

        # Get the customer's name
        while True:
            customer_name = input("Please enter the name of the Customer: ")
            if customer_name.strip():  # Check if the input is not empty
                break
            print("Please enter a valid customer name.")

        # Get the customer's phone number
        while True:
            phone_number = input("Please enter the phone number of the Customer: ")
            if phone_number.strip() and phone_number.isdigit():  # Check if the input is not empty and only contains digits
                break
            print("Please enter a valid phone number.")

        # Initialize a list to store the purchased items
        purchased_items = []
        # Loop until the customer is done purchasing
        while True:
            # Get the ID of the item to sell
            while True:
                try:
                    item_id = int(input("Please Provide the ID of the Item you want to sell: "))
                    if item_id not in stock_dict:
                        print("Invalid Item ID. Please try again.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid item ID.")

            # Get the quantity of the item to sell
            while True:
                try:
                    quantity = int(input("Please Provide the quantity of '" + stock_dict[item_id]['Product Name'] + "' you want to sell: "))
                    if quantity <= 0:
                        print("Quantity must be greater than 0. Please try again.")
                        continue
                    if quantity > stock_dict[item_id]['Quantity']:
                        print("Only " + str(stock_dict[item_id]['Quantity']) + " items available. Please enter a valid quantity.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid quantity.")

            # Update the stock quantity
            stock_dict[item_id]['Quantity'] -= quantity
            display_furniture(stock_dict)
            # Calculate the total price
            total_price = quantity * stock_dict[item_id]['Price']
            # Add the item to the purchased items list
            purchased_items.append({
                "ID": item_id,
                "Manufacturer": stock_dict[item_id]['Manufacturer'],
                "Product Name": stock_dict[item_id]['Product Name'],
                "Quantity": quantity,
                "Price": stock_dict[item_id]['Price'],
                "Total Price": total_price
            })
           
            # Ask if the customer wants to add another item
            while True:
                another = input("Do you want to add another item? (Y/N): ").upper()
                if another in ["Y", "N"]:
                    break
                print("Invalid input. Please enter Y or N.")

            if another != "Y":
                break

        # Calculate the shipping cost
        shipping_cost = 0
        while True:
            delivery = input("Dear customer, do you want your furniture to be shipped? (Y/N): ").upper()
            if delivery in ["Y", "N"]:
                break
            print("Invalid input. Please enter Y or N.")

        if delivery == "Y":
            while True:
                location = input("Dear customer, is the shipping location inside or outside valley? Type Inside(I) or Outside(O): ").upper()
                if location in ["I", "O"]:
                    break
                print("Invalid input. Please enter I or O.")
            if location == "I":
                shipping_cost = 30
            elif location == "O":
                shipping_cost = 80

        # Generate the invoice
        write.generate_invoice_sale(customer_name, phone_number, purchased_items, shipping_cost)
        print_generate_invoice_sale(customer_name, phone_number, purchased_items, shipping_cost)
               
    except Exception as e:
        print("An error occurred while selling furniture: ", str(e))
   

# 6. Operations: Purchase Furniture
def purchase_furniture(stock_dict):
    """
    This function allows an employee to purchase furniture.
   
    Parameters:
    stock_dict (dict): A dictionary containing the available furniture stock.
   
    Returns:
    None
    """
    try:
        # Get the employee's name
        while True:
            employee_name = input("Please enter your name (Employee): ")
            if employee_name.strip():  # Check if the input is not empty
                break
            print("Please enter a valid employee name.")

        # Get the employee's phone number
        while True:
            phone_number = input("Please enter your number (Employee): ")
            if phone_number.strip() and phone_number.isdigit():  # Check if the input is not empty and only contains digits
                break
            print("Please enter a valid phone number.")

        # Display the available furniture
        display_furniture(stock_dict)

        # Initialize a list to store the purchased items
        purchased_items = []
       
        # Loop until the employee is done purchasing
        while True:
            # Get the ID of the item to purchase
            while True:
                try:
                    item_id = int(input("Please Provide the ID of the Item you want to purchase: "))
                    if item_id not in stock_dict:
                        print("Invalid Item ID. Please try again.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid item ID.")

            # Get the quantity of the item to purchase
            while True:
                try:
                    quantity = int(input("Please Provide the quantity of '" + stock_dict[item_id]['Product Name'] + "' you want to purchase: "))
                    if quantity <= 0:
                        print("Quantity must be greater than 0. Please try again.")
                        continue
                    if quantity > stock_dict[item_id]['Quantity']:
                        print("Only " + str(stock_dict[item_id]['Quantity']) + " items available. Please enter a valid quantity.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid quantity.")

            # Update the stock quantity
            stock_dict[item_id]['Quantity'] += quantity
            display_furniture(stock_dict)
           
            # Calculate the total price
            total_price = quantity * stock_dict[item_id]['Price']

            # Add the item to the purchased items list
            purchased_items.append({
                "ID": item_id,
                "Manufacturer": stock_dict[item_id]['Manufacturer'],
                "Product Name": stock_dict[item_id]['Product Name'],
                "Quantity": quantity,
                "Price": stock_dict[item_id]['Price'],
                "Total Price": total_price
            })

            # Ask if the employee wants to purchase another item
            while True:
                another = input("Do you want to purchase another item? (Y/N): ").upper()
                if another in ["Y", "N"]:
                    break
                print("Invalid input. Please enter Y or N.")

            if another != "Y":
                break

        # Generate the invoice
        write.generate_invoice_purchase(employee_name, phone_number, purchased_items)

        print_generate_invoice_purchase(employee_name, phone_number, purchased_items)
    except Exception as e:
        print("An error occurred while purchasing furniture: ", str(e))
