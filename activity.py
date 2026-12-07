items =["pencil", "eraser", "notebook", "sharpner", "glue"]
stock_counts =[12,0,8,5,3]

inventory = {item: count for item, count in zip(items, stock_counts)}
print("full inventory:", inventory)

in_Stock_items = [item for item in items if inventory[item] > 0]
print("items in stock:", in_Stock_items)

chosen_item = input("Which item do you want to buy? ")

if chosen_item not in inventory or inventory[chosen_item] == 0:
    print(chosen_item, "is out of stock! Stopping the checker.")
    exit()

prices =[10,5,40,15,20]
markup = int(input("enter the markup amount to add to every price: "))

marked_up_prices = list(map(lambda p: p + markup, prices))
print("Marked Up Prices:", marked_up_prices)

item_index = items.index(chosen_item)
chosen_price = marked_up_prices[item_index]
print("price of", chosen_item, "after markup:", chosen_item)

inventory[chosen_item] = inventory[chosen_item] - 1
print(chosen_item, "purchased! remaining stock:", inventory[chosen_item])

print("")
print("===== school store inventory checker ======")
print("Item Bought:", chosen_item)
print("Price Paid:", chosen_price)
print("Updated Inventory:", inventory)
print("=============================================")