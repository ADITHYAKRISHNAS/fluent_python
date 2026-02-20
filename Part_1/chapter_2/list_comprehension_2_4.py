colors = ["Black","white"]
sizes = ["S","M","L"]

tshirt = [(color,size) for color in colors 
                           for size in sizes]

print(tshirt)

for i in tshirt:
    print(i)