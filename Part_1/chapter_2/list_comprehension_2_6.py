colors = ["black","white"]
sizes = ["s","m","l"]

print(list((color, size) for color in colors
                   for size in sizes))