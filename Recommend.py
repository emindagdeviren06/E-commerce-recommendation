import math


#Variables
Number_of_Customers = 0
Number_of_Items = 0
Number_of_Transactions = 0
test_table = []
entry_count = 0
largest_No = 0
table_empty = []
Customer_ID = []
Item_ID = []
angle_table = []
angle_table_empty = []
purchase_history_table = []
positive_entries = []
positive_entries_sum = 0
history_lines = []

#reads the purchase history from the file
with open('history.txt', 'r') as f:
    history_lines = f.readlines()

first_line = history_lines[0].split()
Number_of_Customers = int(first_line[0])
Number_of_Items = int(first_line[1])
Number_of_Transactions = int(first_line[2])

#print the number of customers, items and transactions
for i in history_lines[1:]:
    x = i.split()
    if x[0] + x[1] in positive_entries:
        positive_entries_sum += 0
    else:
        positive_entries_sum += 1
        positive_entries.append(x[0] + x[1])

print(f"Positive entries: {positive_entries_sum} #Unique Items Bought / No Dupes")

purchase_history_table = [[0]*Number_of_Items for x in range(Number_of_Customers)]
for line in history_lines[1:]:
    x = line.split()
    Customer_ID = int(x[0])-1 
    Item_ID = int(x[1])-1
    purchase_history_table[Customer_ID][Item_ID] = 1

angle_table = [[0]*Number_of_Items for x in range(Number_of_Items)]
positive_entries_sum = 0
entry_count = 0


#calculates the angle between items
for i in range(Number_of_Items):
    for j in range(i+1, Number_of_Items):
        Number_of_Transactions = 0
        Number_of_Customers_temp = 0
        Number_of_Items_temp = 0
        for k in range(Number_of_Customers):
            Number_of_Transactions += purchase_history_table[k][i] * purchase_history_table[k][j]
            Number_of_Customers_temp += purchase_history_table[k][i] * purchase_history_table[k][i]
            Number_of_Items_temp += purchase_history_table[k][j] * purchase_history_table[k][j]
        Number_of_Customers_temp = math.sqrt(Number_of_Customers_temp)
        Number_of_Items_temp = math.sqrt(Number_of_Items_temp)
        angle = 90.0
        if Number_of_Customers_temp > 0 and Number_of_Items_temp > 0:
            test_table = Number_of_Transactions/(Number_of_Customers_temp*Number_of_Items_temp)
            if test_table > 1: test_table = 1
            if test_table < -1: test_table = -1
            angle = math.degrees(math.acos(test_table))
        angle_table[i][j] = angle
        angle_table[j][i] = angle
        positive_entries_sum += angle
        entry_count += 1

if entry_count > 0:
    table_empty = positive_entries_sum / entry_count
else:
    table_empty = 90.0
    
print(f"Average angle: {table_empty:.2f} ")

#calculates the angle between the items
query_lines = open('queries.txt').readlines()
for query in query_lines:
    cart = query.strip().split()
    print(f"Shopping cart: {' '.join(cart)}")
    match_ID = {}
    for i in cart:
        item_id = int(i)-1
        if item_id < Number_of_Items:  
            largest_No = None
            angle_table_empty = 90.0
            for other in range(Number_of_Items):
                other_id = other+1
                if str(other_id) not in cart:  
                    current_angle = angle_table[item_id][other]
                    if current_angle < angle_table_empty:
                        angle_table_empty = current_angle
                        largest_No = other_id
            if largest_No:
                print(f"Item: {i}; match: {largest_No}; angle: {angle_table_empty:.2f}")
                if largest_No not in match_ID or angle_table_empty < match_ID[largest_No]:
                    match_ID[largest_No] = angle_table_empty
            else:
                print(f"Item: {i} no match")
        else:
            print(f"Item: {i} no match")
    Customer_ID = sorted(match_ID, key=lambda x: match_ID[x])
    print(f"Recommend: {' '.join(str(x) for x in Customer_ID)}")
    
    
    
    #test_table.append(i[0:len(i) - 1])
#test_table.split()
#print(test_table) 
#print("Shopping cart: ")

