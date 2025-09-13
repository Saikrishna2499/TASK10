#  Write a program for Python Built-in functions with dictionary as given 


# II. max() and min()
salaries = {'John': 7500, 'Emma': 8000, 'Brad': 500, 'Alice': 9000}

max_salary = max(salaries.values())
min_salary = min(salaries.values())

print(f"Maximum salary: {max_salary}")
print(f"Minimum salary: {min_salary}")

# III. len()
my_dict = {'name': 'Alice', 'age': 30, 'city': 'New York'}
length = len(my_dict)
print(f"Length of the dictionary: {length}")

# IV. all() and any()
dict_with_true_values = {'a': True, 'b': 1, 'c': 'hello'}
dict_with_false_value = {'x': True, 'y': 0, 'z': 'world'}

print(f"All values are truthy in dict_with_true_values: {all(dict_with_true_values.values())}")
print(f"Any value is truthy in dict_with_false_value: {any(dict_with_false_value.values())}")

# V. type()
my_variable = {'key': 'value'}
variable_type = type(my_variable)
print(f"Type of my_variable: {variable_type}")