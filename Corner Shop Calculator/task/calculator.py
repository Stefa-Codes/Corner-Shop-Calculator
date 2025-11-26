Bubblegum = 202
Toffee = 118
Ice_cream = 2250
Milk_chocolate = 1680
Doughnut = 1075
Pancake = 80
total = Bubblegum + Toffee + Ice_cream + Milk_chocolate + Doughnut + Pancake

print("Earned amount:")# Write your code here
print("Bubblegum: $" + str(Bubblegum))
print("Toffee: $" + str(Toffee))
print("Ice cream: $" + str(Ice_cream))
print("Milk chocolate: $" + str(Milk_chocolate))
print("Doughnut: $"  +  str(Doughnut))
print("Pancake: $" +  str(Pancake))
print()
print("Income: $" +  str(total))

staff = int(input("Staff expenses:\n"))
other = int(input("Other expenses:\n"))

net = total - staff - other
print("Net income: $" + str(net))