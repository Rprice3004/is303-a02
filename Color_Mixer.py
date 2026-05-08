"""
Rachel Price
IS 303 - A02

Color Mixer
Color Mixer is a program that tells the user what color they get by mixing two primary colors.

Inputs:
- First primary color (red, blue, yellow) (string)
- Second primary color (red, blue, yellow) (string)

Processes:
- Validate that both inputs are valid primary colors (red, blue, yellow)
- Determine the resulting color based on the combination of the two primary colors
- Handle cases where the same color is entered twice
- Handle invalid inputs

Outputs:
- Print the resulting color from mixing the two primary colors
- Print an error message if any input is invalid

"""

color1 = input("Enter a primary color (red, blue, yellow): ").strip().lower()
color2 = input("Enter another primary color (red, blue, yellow): ").strip().lower()

valid_colors = ["red", "blue", "yellow"]

if color1 == color2:
    print(f"Mixing {color1} + {color2} = {color1}!")

elif (color1 == "red" and color2 == "blue") or (color1 == "blue" and color2 == "red"):
    print(f"Mixing {color1} + {color2} = purple!")

elif (color1 == "red" and color2 == "yellow") or (color1 == "yellow" and color2 == "red"):
    print(f"Mixing {color1} + {color2} = orange!")

elif (color1 == "blue" and color2 == "yellow") or (color1 == "yellow" and color2 == "blue"):
    print(f"Mixing {color1} + {color2} = green!")

else:
    print("Error: Invalid color entered. Please enter red, blue, or yellow.")

print("Color Mixer Results")