from datetime import datetime

def read_stock_file(filename):
    """
    Reads the stock file and returns a dictionary of stock items.

    filename (str): The name of the stock file.

    A dictionary of stock items where each key is the item ID and each value is a dictionary which contains the item's manufacturer, product name, quantity, and price.
    """
    # Initializing an empty dictionary to store the stock items
    stock_dict = {}
    
    # Opening the stock file in read mode
    with open(filename, "r") as file:
        # Iterate over each line in the file
        for line in file:
            # Strip the line of leading and trailing whitespace and split it into a list of values
            line = line.strip().split(",")
            
            # Creating a dictionary for the current stock item
            stock_item = {
                "Manufacturer": line[1],  # Manufacturer of the item
                "Product Name": line[2],  # Name of the product
                "Quantity": int(line[3]),  # Quantity of the item in stock
                "Price": float(line[4].replace("$", ""))  # Price of the item
            }
            
            # Adding the stock item to the dictionary with its ID as the key
            stock_dict[int(line[0])] = stock_item
    
    # Returning the dictionary of stock items
    return stock_dict
