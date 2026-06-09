# Prompt the user to enter the length of the rectangle
length_rectangle = float(input("Enter the length of the rectangle: "))
# Prompt the user to enter the width of the rectangle
width_rectangle = float(input("Enter the width of the rectangle: "))
# Calculate the area using the formula: length * width
area = length_rectangle * width_rectangle
# Display the calculated area
print(f"The area of the rectangle is rounded to two decimal places: {round(area, 2)}")