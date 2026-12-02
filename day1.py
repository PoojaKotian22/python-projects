#Day-1
#Print() = Console.log()
print("day1")
print("Hello ERP World!") 
print("Invoice", "INV-001", "Paid")          
print("Invoice", "INV-001", sep=" | ")        
print("Loading...", end=" ")                  
print("Done!")      


# Data type
customer = "Acme Traders"   
credit_limit = 50000        
discount = 5.5              
is_vip = False              
manager = None              

# Type() method
print(type(customer))       
print(type(credit_limit))   
print(type(discount))       
print(type(is_vip))         
print(type(manager))       

#literals
product = "Office Chair"                  
qty = 3                                  
price = 120.0                             
total = qty * price                       
print(f"{qty} x {product} = ${total}")     

#Input
name=input("Enter name");
print(f"welcome, {name} !") 


qty = int(input("Enter Quantity: "))
price = float(input("Enter Price: "))
#.2f-Decimal
print(f"total: {qty*price:.2f}")  


# Mini program

COMPANY_NAME="TECHNOMERS"
TAX_RATE= 0.18 

print(f"==={COMPANY_NAME}===")
customer = input("Customer name: ")
product = input("Product name: ")
qty = int(input("Quantity"))
unit_price =  float(input("Unit price: "))

subtotal = qty * unit_price
tax = subtotal* TAX_RATE
grand_total = subtotal + tax

print("\n----- SALES ORDER -----")                    
print(f"Customer : {customer}")                       
print(f"Product  : {product}")                        
print(f"Qty      : {qty}")                            
print(f"Subtotal : {subtotal:.2f}")                   
print(f"Tax (18%): {tax:.2f}")                          
print(f"Total    : {grand_total:.2f}") 

#Example
print(10 / 4)
print(10 // 4)
print("10" + "4")
print(int("10") + 4)
print(type(3.0))
print("Total:", 100, sep="")