# 4-13. Buffet: A buffet-style restaurant offers only five basic foods . Think of five 
# simple foods, and store them in a tuple .
# •	Use a for loop to print each food the restaurant offers .
# •	Try to modify one of the items, and make sure that Python rejects the 
# change .
# •	The restaurant changes its menu, replacing two of the items with different 
# foods . Add a block of code that rewrites the tuple, and then use a for 
# loop to print each of the items on the revised menu 
buffet_foods = ('Rice', 'Chicken Curry', 'Lentils', 'Salad', 'Mixed Veg')
print("Original Menu:")
for food in buffet_foods:
    print(food)
print("\nRevised Menu (The restaurant changed two items):")
buffet_foods = ('Fried Rice', 'Beef Roast', 'Lentils', 'Salad', 'Mixed Veg')
for food in buffet_foods:
    print(food)
