#Strings and String Methods

name = "Acme traders" 
print(f"HAI {name}")
invoice = "INV-2026-00042"

print(len(invoice))
print(invoice[4]) 
print(name.upper())
print(name.lower())
print(name.title())

raw = "   pooja@gmail.com   "   
print(raw.strip())
print(raw.lstrip())
print(raw.rstrip()) 

email = "accounts@acmetraders.com"
print("@" in email)
print(email.startswith("accounts"))
print(email.endswith(".com"))
print(email.find("@"))
print(email.count("c"))
print(email.find("#"))


phone =" 98-450-12435"
print(phone.replace("-",""))   


line = "SKU-1001, Office Chair, 4500, 25"
parts = line.split(",")
print(parts) 
print(parts[1]) 

words = ["Acme", "Traders", "Pvt", "Ltd"]
print(" ".join(words))
print("-".join(words)) 

print("12345".isdigit()) 
print("123a56".isdigit())
print("Pooja".isalpha())  

print("42".zfill(5)) 

raw_name = "   aCME   tRADERS  "
clean = raw_name.strip().title()
print(clean)  

item = "Office Chair"
qty = 3
price = 4500

print(f"{item:<15}|{qty:>5}|{price:>10.2f}")
print(f"{'Desk':<15}|{1:>5}|{12000:>10.2f}")

