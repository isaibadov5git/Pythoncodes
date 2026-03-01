# Step 1: Defining the cat name generator
def cat_name_generator():
    cat_names = ["Whiskers", "Fluffy", "Mittens", "Shadow", "Oliver"]
    for name in cat_names:
        yield name

#Allows a function to produce a series of values, one at a time, without terminating the function. 
#It creates a generator.


# Step 2: Creating an instance of the generator
cat_name_gen = cat_name_generator()

# Step 3: Calling next() to get the first name
first_cat_name = next(cat_name_gen)
print(first_cat_name)

## Step 4: Calling next() to get the second name
second_cat_name = next(cat_name_gen)
print(second_cat_name)

#Another example:

def generate_squares(n):
    for i in range(n):
        yield i * i

# Create a generator
squares_generator = generate_squares(4)

# Iterate over the generator
for square in squares_generator:
    print(square)

print(type(squares_generator))
# Output:
# 0
# 1
# 4
# 9
