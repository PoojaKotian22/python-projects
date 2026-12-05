#Lists 
products = ["Laptop", "Mouse", "Keyboard"]     
prices = [55000, 800, 1500]                    
mixed = ["SKU-01", 10, 99.5, True, None]       
empty = []    


products = ["Laptop", "Mouse", "Keyboard", "Monitor"]

print(products[0])       # Laptop
print(products[-1])      # Monitor
print(products[1:3])     # ['Mouse', 'Keyboard']
print(len(products))     # 4

products[1] = "Wireless Mouse"
print(products)   # ['Laptop', 'Wireless Mouse', 'Keyboard', 'Monitor']


cart = ["Laptop", "Mouse"]

cart.append("Keyboard")        # add to end        (JS: push)
cart.insert(0, "Monitor")      # add at position 0 (JS: unshift / splice)
print(cart)                    # ['Monitor', 'Laptop', 'Mouse', 'Keyboard']

cart.remove("Mouse")           # remove by value
last = cart.pop()              # remove and return the last item (JS: pop)
print(last)                    # Keyboard
print(cart)                    # ['Monitor', 'Laptop']

print("Laptop" in cart)        # True  (JS: includes)
print(cart.index("Laptop"))    # 1     (JS: indexOf, but errors if missing)  


amounts = [1200, 450, 3000, 800]

print(sum(amounts))       # 5450
print(max(amounts))       # 3000
print(min(amounts))       # 450
print(sorted(amounts))    # [450, 800, 1200, 3000]  (new list)
amounts.sort(reverse=True)  # sorts the original list in place
print(amounts)            # [3000, 1200, 800, 450] 

#The for Loop
products = ["Laptop", "Mouse", "Keyboard"]

for product in products:
    print(product) 

amounts = [1200, 450, 3000]
total = 0                     # start at zero
for amount in amounts:
    total += amount           # add each amount
print(total)                  # 4650     

#Dictionaries
customer = {                          # Line 1
    "name": "Acme Traders",           # Line 2
    "city": "Bengaluru",              # Line 3
    "credit_limit": 50000,            # Line 4
    "is_active": True,                # Line 5
} 

#Adding, changing and deleting
customer["phone"] = "9845012345"     # add a new key
customer["credit_limit"] = 75000     # change an existing one
del customer["is_active"]            # delete a key
print("phone" in customer)           # True: 'in' checks KEYS

