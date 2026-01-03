menu={
    'Dosa': 100,
    'Manchurian':120,
    'Panjabi':250,
    'Pani-Puri':50,
    'Coffee':80,
    'Cold-Drinks':30
}

print("Welcome to My Cafe!!")
print("Dosa: 100rs\nManchurian:120rs\nPanjabi:250rs\nPani-Puri:50rs\nCoffee:80rs\nCold-Drinks:30rs")

order_total=0

item_1=input("Enter the name of item you want to order=")
if item_1 in menu:
    order_total = order_total + menu[item_1]
    print(f"your item {item_1} has been added to your order")
    
else:
    print(f"order item {item_1} is not available yet")

item=input("Do you want to add another item ? (Yes/NO)=")
if item == "Yes":
    item_2=input("Enter the name of second item=")
    if item_2 in menu:
        order_total= order_total + menu[item_2]
        print(f"item {item_2}has been added to order")
    else:
        print(f"order item {item_2} is not available") 
        
print(f"The toatl amount of item to pay is   {order_total}")   

print("Thank You, For Visit My Cafe.")        