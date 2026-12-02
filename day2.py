# Arithmetic Operators
a = 17
b = 5

print(a + b)    #   addition
print(a - b)    #   subtraction
print(a * b)    #   multiplication
print(a / b)    #   division (always gives a float)
print(a // b)   #   floor division (drops the decimal part)
print(a % b)    #   remainder (modulo)
print(a ** b)   #   power (17 to the power of 5)   

total_items = 53                                     
box_capacity = 12                                     
full_boxes = total_items // box_capacity              
leftover = total_items % box_capacity                
print(f"{full_boxes} full boxes, {leftover} loose items")   


#Assignment Shortcuts
stock = 100
stock -= 30     
stock += 50     
stock *= 2      
print(stock)

#Comparison Operators
print(5 == 5)    
print(5 != 3)    
print(5 > 3)      
print(5 < 3)      
print(5 >= 5)     
print(5 <= 4)    

#Logical Operators
in_stock = True
is_paid = False

print(in_stock and is_paid)   # False: both must be True
print(in_stock or is_paid)    # True: at least one is True
print(not is_paid)            # True: flips the value


#if / elif / else, and Indentation
amount = 7500                                  

if amount > 10000:                             
    print("Needs manager approval")            
elif amount > 5000:                            
    print("Needs supervisor approval")         
else:                                          
    print("Auto-approved")                     

#One-line ternary
paid = True
status = "Closed" if paid else "Open"
print(status)    # Closed

