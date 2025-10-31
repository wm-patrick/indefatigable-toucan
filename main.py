#William Shaw
#W4D1 Assignment
#10/28/2025
#Personal Database Project

#Refelection:

#This exercise gave me a great understanding of lists and dictionaries, in particular how to create and manipulate them. I found that working with dictionaries was much more challenging, as coding and keeping in mind all of the key value pairs and how to work within those parameters was more complex. Dictionaries involve both hard and curly brackets and while they are more powerful and you can do a lot more with them, there's much more to remember. In future projects, I will likely be using lists and dictionaries frequently as they allow for the organization of data (types of baseball cards, number of visitors to the orchard last Sunday and how much each paid, etc.) so that data might be used to tell a story and predict future outcomes. I definitely want to explore file writing more and would really like being able to create clean, nicely-formatted and professional-looking files with my data.

#====================INITIALIZATION=======================

grocery_database = []

#====================FUNCTIONS=============================

#-----------------Function to ADD ITEM------------------
def add_item():
  """Function allows user to add item name, number of items, cost per item, and store at which purchased."""
  
  item = {}
  item["name"] = input("Enter item name: ")
  item["number"] = input("Enter number of units: ")
  item["cost"] = input("Enter the cost: ")
  item["store"] = input("Enter the store where you will purchase: ")

  grocery_database.append(item)
  print("Item added successfully!")

#-----------------Function to VIEW ITEMS------------------------------

def view_all():
  """Prints items to the console or informs user that there are no items."""
  
  if not grocery_database:
    print("No items in database!")
    return
  for i, item in enumerate(grocery_database, 1):
    print(f"\n--- Item {i} ---")
    for key, value in item.items():
      print(f"{key}:{value}")

#-----------------Function to SEARCH ITEMS ----------------------------

def search_items():
  """Allows user to search for an item."""
  
  search_term = input("Search for: ").lower()
  found = False

  for item in grocery_database:
    if search_term in str(item.values()).strip().lower():
      print(item)
      found = True

  if not found:
    print("No items found!")

#-----------------Function to UPDATE ITEMS ----------------------------

def update_item():
  """Allows user to select an item number and update values in the selected dictionary"""

  while True:
    try:
      item_number = int(input("Which item number would you like to update?: "))
      
      if 1<= item_number <= len(grocery_database): 
        break
      else:
        print("Invalid Selection!")
        
    except ValueError:
      print("Please enter a valid number.")

  selected_item = grocery_database[item_number - 1]
    
  print(f"You chose to update item number: {selected_item['name']}")
    
  print("What would you like to update?\n")
  key_list = ["1. Name", "2. Number of items", "3. Cost", "4. Store"]
  for item in key_list:
    print(item)
        
  while True:
    user_choice = input("Please enter a choice (1-4): ")
    
    if user_choice == '1':
      selected_item["name"] = input("Enter new item name: ")
      break
    elif user_choice == '2':
      selected_item["number"] = input("Enter a new number of items: ")
      break
    elif user_choice == '3':
      selected_item["cost"] = input("Enter a new item cost: ")
      break
    elif user_choice == '4':
      selected_item["store"] = input("Enter a new store: ")
      break
    else:
      print("Invalid choice.")
      return
      
  print("Item updated successfully!")
  print(selected_item)

#--------------------Function to DELETE ITEMS----------------------------

def delete_item():
  """Allows user to delete an item from the grocery database with confirmation."""
  view_all()

  while True:
    try:
      item_number = int(input("Which item number would you like to delete?: "))

      if 1<= item_number <= len(grocery_database): 
        break
      else:
        print("Invalid Selection!")

    except ValueError:
      print("Please enter a valid number.")

  selected_item = grocery_database[item_number - 1]

  print(f"\nYou chose to delete item number: {selected_item['name']}")
  confirm = input("Are you sure you want to delete this item? (y/n): ").lower()

  if confirm == 'y':
    del grocery_database[item_number - 1]
    print("Item deleted successfully.")
  else:
    print("Deletion canceled.")

#----------------------Function to EXPORT GROCERY DATABASE---------------------

def export_to_file():
  """Exports the grocery list to a txt file."""

  if not grocery_database:
    print("No items to export!")
    return

  try:
    with open("grocery_list.txt", "w") as file:
      file.write("==========Grocery Database Export==========\n\n")
      for i, item in enumerate(grocery_database, 1):
        file.write(f"------Item {i} ------\n")
        for key, value in item.items():
          file.write(f"{key}:{value}\n")
        file.write("\n")

    print("Database exported successfully to grocery_list.txt!")

  except Exception as e:
    print("An error occurred while exporting: ", e)
    
#---------------------MAIN FUNCTION------------------------------ 

def main():
  """Drives the logic for the program. Prints main menu choices."""
  
  while True:
    print("\n===== My Grocery Database =====")
    
    menu_options = ["1. Add new item", 
                    "2. View all items", 
                    "3. Search items", 
                    "4. Update item", 
                    "5. Delete item",
                    "6. Export to file", 
                    "7. Exit"]
    
    for i in range(len(menu_options)):
      print(menu_options[i])

    choice =  input("\nChoose an option: ")
    
    if choice in ('1', '2', '3', '4', '5', '6', '7'):
      if choice == '1':
        add_item()
      elif choice == '2':
        if grocery_database:
          view_all()
        else:
          print("No items in database!")
      elif choice == '3':
        if grocery_database:
          search_items()
        else:
          print("No items in database!")
      elif choice == '4':
        if grocery_database:
          update_item()
        else:
          print("No items in database!")
      elif choice == '5':
        if grocery_database:
          delete_item()
        else:
          print("No items in database!")
      elif choice == '6':
        if grocery_database:
          export_to_file()
        else:
          print("No items to export!")
      elif choice == '7':
        print("Goodbye!")
        break
      else:
        print("Invalid Choice.")

#----------------------RUN PROGRAM------------

if __name__ == "__main__":
  main()
  

  
  