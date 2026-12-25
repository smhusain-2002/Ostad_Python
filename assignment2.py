# def remove_duplicate(numbers):
#   uniq = numbers.copy()
#   for val in numbers:
#     while uniq.count(val) > 1:
#       uniq.remove(val)
#   return {
#       "Orig": numbers,
#       "Uniq": uniq,
#       "Count": len(uniq)
#   }


# list_input = input("Enter a list of numbers separated by commas: ")
# numbers_list = [float(num.strip()) for num in list_input.split(",")]

# result = remove_duplicate(numbers_list)

# print("Original List:", result["Orig"])
# print("Unique List:", result["Uniq"])
# print("Count of Unique numbers:", result["Count"])

##########################################

##########################################

# def set_operations(set_a=None, set_b=None):
#     """Return union, intersection and difference of two sets.
#     Either set may be omitted; it defaults to an empty set."""
#     if set_a is None:
#         set_a = set()
#     if set_b is None:
#         set_b = set()
#     return {
#         "union": set_a | set_b,
#         "intersection": set_a & set_b,
#         "difference (A - B)": set_a - set_b,
#     }


# def shows(title, result):
#     print(f"--- {title} ---")
#     for name, value in result.items():
#         print(f"{name:20}: {sorted(value)}")
#     print()


# a = {1, 2, 3, 4, 2.3, 123, 2.5}
# b = {3, 4, 5, 6, 2.0, 125, 1.3}

# a = set(input("Enter items for A Set separated by spaces: ").split())
# b = set(input("Enter items for B Set separated by spaces: ").split()) 


# shows("Both sets given", set_operations(set_a=a, set_b=b))
# shows("Only set_a given", set_operations(set_a=a))
# shows("Only set_b given", set_operations(set_b=b))
# shows("No sets given", set_operations())

# result = set_operations(set_a=a, set_b=b)

# for name, value in result.items():
#     print(f"{name:20}: {sorted(value)}")


##########################################

##########################################

# Tuple with mixed data types: str, int, float, bool
Tuple_student1 = ("Rahim", 25, 3.75, True)

# Unpacking into separate variables
name, age, gpa, is_active = Tuple_student1
print("Name     :", name)
print("Age      :", age)
print("GPA      :", gpa)
print("Active   :", is_active)

# Comparing with another tuple (compared element by element, left to right)
Tuple_student2 = ("Rahim", 30, 3.50, False)

print("\nstudent == other:", Tuple_student1 == Tuple_student2)   # False
print("student != other:", Tuple_student1 != Tuple_student2)     # True
print("student <  other:", Tuple_student1 < Tuple_student2)      # True  (first elements equal, then 25 < 30)
print("student >  other:", Tuple_student1 > Tuple_student2)      # False
print("student <= other:", Tuple_student1 <= Tuple_student2)     # True
print("student >= other:", Tuple_student1 >= Tuple_student2)     # False

# ---------------------------------------------------------------
# Difference between lists and tuples in Python:
#
# 1. Mutability: a list is MUTABLE (you can add, remove or change
#    items after creation), while a tuple is IMMUTABLE (it cannot
#    be changed once created).
#       my_list = [1, 2, 3];  my_list[0] = 99   # works
#       my_tuple = (1, 2, 3); my_tuple[0] = 99  # TypeError
#
# 2. Syntax: lists use square brackets [], tuples use parentheses ().
#
# 3. Use case: lists are for collections that change; tuples are
#    for fixed data (e.g. coordinates, records). Tuples are also
#    slightly faster and use less memory, and can be used as
#    dictionary keys because they are immutable.
# ---------------------------------------------------------------
