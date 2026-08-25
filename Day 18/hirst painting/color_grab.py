import colorgram as cg

colors = cg.extract('D:\Codes\Python\Day 18\hirst painting\painting.jpg', 50) # this is an object that contains the colors extracted from the image
'''
Color object contains:
 ├── rgb  →  Rgb(r=243, g=243, b=245) rgb is an object too inside the Color object and which has methods like r, g, b to get the colors
 ├── hsl  →  Hsl(h=230, s=10, l=100)
 └── proportion → 0.69
'''



extracted_colors = []

for items in colors:
    red = items.rgb.r # we are using the rgb attribute to get the color values
    green = items.rgb.g
    blue = items.rgb.b
    extraction = (red, green, blue)
    extracted_colors.append(extraction)

print(extracted_colors)