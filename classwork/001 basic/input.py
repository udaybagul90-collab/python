a = input("Enter a number: ")
print("You entered:", a)

name = input("Enter your name: ")
print("Hello, " + name + "! Welcome to Python programming.")

vehicles = ['RX100', 'Scorpio', "Verna",  "Verna",'RX100', 'Scorpio', "Verna", "Standard", "i10"]

vehicles.append("Jeep")


gadiya = vehicles.copy()
print("\n")

gadiya.clear()
for gadiya in gadiya:
    print(gadiya)
    
    
print("\n")
    
for gadiya in vehicles:
    print(vehicles)

inp = input("Select any vehical which you want to count : ")
total = gadiya.count(inp) 

print(f" There Are Total {total} {inp}")

