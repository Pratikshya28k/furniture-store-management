#Write to the Stock File
from datetime import datetime

def write_stock_file(filename, stock_dict):
    """
    Write the contents of the stock dictionary to a file.

    Parameters:
    filename (str): The name of the file to write to.
    stock_dict (dict): A dictionary containing the stock data.
    """
    with open(filename, "w") as file:
        for item_id, item in stock_dict.items():
            # Write the item data to the file
            file.write(str(item_id) + "," + item['Manufacturer'] + "," + item['Product Name'] + "," + str(item['Quantity']) + "," + "$" + str(item['Price']) + "\n")

def generate_invoice_sale(customer_name, phone_number, purchased_items, shipping_cost):
    """
    Generate an invoice for the given customer and purchased items.

    Parameters:
    customer_name (str): The name of the customer.
    phone_number (str): The phone number of the customer.
    purchased_items (list): A list of dictionaries containing the purchased items.
    shipping_cost (float): The cost of shipping.
    """
    today_date_and_time = datetime.now()
    total = sum(item['Total Price'] for item in purchased_items)
    vat = total * 0.13
    grand_total = total + vat + shipping_cost

    year = str(datetime.now().year)
    month = str(datetime.now().month)
    day = str(datetime.now().day)
    hour = str(datetime.now().hour)
    minute = str(datetime.now().minute)
    second = str(datetime.now().second)

    unique = year+month+day+hour+minute+second
    
    today_date_and_time = year + "-" + month + "-" + day + " " + hour + ":" + minute + ":" + second

    # Generate the invoice name
    invoice_name = customer_name + "_" + phone_number + year + month + day + hour + minute + second + ".txt"

    with open(invoice_name, "w") as file:
        # Write the invoice header
        file.write("\n")
        file.write("\t\t\t BRJ Furniture Shop Bill\n")
        file.write("\t\t Sitapaila, Kathmandu | Phone No: 9842228777\n")
        file.write("-------------------------------------------------------------------------\n")
        file.write("Furniture Details:\n")
        file.write("-------------------------------------------------------------------------\n")

        # Write the customer details
        file.write("Invoice Number: " + unique + "\n")
        file.write("Name of the Customer: " + customer_name + "\n")
        file.write("Contact number: " + phone_number + "\n")
        file.write("Date and time of purchase: " + str(today_date_and_time) + "\n")
        file.write("-------------------------------------------------------------------------\n")
        file.write("Purchase Details:\n")
        file.write("------------------------------------------------------------------------------------------------------------------\n")
        file.write("ID \tItem Brand \t\t\tItem Name \tQuantity \tPrice \t\tTotal\n")
        file.write("------------------------------------------------------------------------------------------------------------------\n")

        # Write the purchase details
        for item in purchased_items:
            file.write(str(item['ID']) + " \t" + item['Manufacturer'][:25] + " " * (25 - len(item['Manufacturer'][:25])) + " \t" + item['Product Name'] + " \t" + str(item['Quantity']) + " \t\t$" + str(item['Price']) + " \t\t$" + str(item['Total Price']) + "\n")
        file.write("------------------------------------------------------------------------------------------------------------------\n")

        # Write the total, VAT, and shipping cost
        file.write("Total Amount: $" + str(total) + "\n")
        file.write("13% VAT: $" + str(vat) + "\n")
        file.write("Shipping Cost: $" + str(shipping_cost) + "\n")
        file.write("------------------------------------------------------------------------------------------------------------------\n")

        # Write the grand total
        file.write("Grand Total: $" + str(grand_total) + "\n")

def generate_invoice_purchase(employee_name, phone_number, purchased_items):
    """
    Generate an invoice for the given customer and purchased items.

    Parameters:
    customer_name (str): The name of the customer.
    phone_number (str): The phone number of the customer.
    purchased_items (list): A list of dictionaries containing the purchased items.
    shipping_cost (float): The cost of shipping.
    """
    year = str(datetime.now().year)
    month = str(datetime.now().month)
    day = str(datetime.now().day)
    hour = str(datetime.now().hour)
    minute = str(datetime.now().minute)
    second = str(datetime.now().second)

    today_date_and_time = year + "-" + month + "-" + day + " " + hour + ":" + minute + ":" + second
    unique = year+month+day+hour+minute+second
    
    total = sum(item['Total Price'] for item in purchased_items)
    vat = total * 0.13
    grand_total = total + vat

    # Generate the invoice name
    invoice_name = employee_name + "_" + phone_number + year + month + day + hour + minute + second + ".txt"

    with open(invoice_name, "w") as file:
        # Write the invoice header
        file.write("\n")
        file.write("\t\t\t BRJ Furniture Shop Bill\n")
        file.write("\t\t Sitapaila, Kathmandu | Phone No: 9842228777\n")
        file.write("-------------------------------------------------------------------------\n")
        file.write("Furniture Details:\n")
        file.write("-------------------------------------------------------------------------\n")

        # Write the customer details
        file.write("Invoice Number: " + unique + "\n")
        file.write("Name of the Customer: " + employee_name + "\n")
        file.write("Contact number: " + phone_number + "\n")
        file.write("Date and time of purchase: " + str(today_date_and_time) + "\n")
        file.write("-------------------------------------------------------------------------\n")
        file.write("Purchase Details:\n")
        file.write("------------------------------------------------------------------------------------------------------------------\n")
        file.write("ID \tItem Brand \t\t\tItem Name \tQuantity \tPrice \t\tTotal\n")
        file.write("------------------------------------------------------------------------------------------------------------------\n")

        # Write the purchase details
        for item in purchased_items:
            file.write(str(item['ID']) + " \t" + item['Manufacturer'][:25] + " " * (25 - len(item['Manufacturer'][:25])) + " \t" + item['Product Name'] + " \t" + str(item['Quantity']) + " \t\t$" + str(item['Price']) + " \t\t$" + str(item['Total Price']) + "\n")
        file.write("------------------------------------------------------------------------------------------------------------------\n")

        # Write the total, VAT, and shipping cost
        file.write("Total Amount: $" + str(total) + "\n")
        file.write("13% VAT: $" + str(vat) + "\n")

        file.write("------------------------------------------------------------------------------------------------------------------\n")

        # Write the grand total
        file.write("Grand Total: $" + str(grand_total) + "\n")

