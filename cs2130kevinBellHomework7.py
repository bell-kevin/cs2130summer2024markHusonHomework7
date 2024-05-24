# Kevin Bell
# Homework 7
# CS 2130
# Dr. Mark Huson
# File: cs2130kevinBellHomework7.py
# Program - Manipulating Bits: Sets and Set Operations 
# This program reads in the elements of two sets, performs 
# the specified set operations using bit manipulation, 
# and then displays the results.

# This function sets the bit at the specified position to 1.
def set_bit(value, bit):
    return value | (1 << bit)

# This function sets the bit at the specified position to 0.
def clear_bit(value, bit):
    return value & ~(1 << bit)

# This function returns True if the bit at the specified position is 1, otherwise False.
def is_set(value, bit):
    return value & (1 << bit) != 0

# This function returns the complement of the set.
def complement(set_bits, universe=0b1111111111):
    return ~set_bits & universe

# This function returns the union of two sets.
def union(set_a, set_b):
    return set_a | set_b

# This function returns the intersection of two sets.
def intersection(set_a, set_b):
    return set_a & set_b

# This function returns the difference of two sets.
def difference(set_a, set_b):
    return set_a & ~set_b

# This function returns the symmetric difference of two sets.
def symmetric_difference(set_a, set_b):
    return (set_a | set_b) & ~(set_a & set_b)

# This function reads in the elements of a set.
def read_set(prompt):
    num_elements = int(input(prompt))
    set_bits = 0
    for i in range(1, num_elements + 1):
        while True:
            try:
                element = int(input(f"Please enter element {i}: "))
                if 0 <= element <= 9:
                    set_bits = set_bit(set_bits, element)
                    break
                else:
                    print("Value entered is not allowed, please try again.")
            except ValueError:
                print("Invalid input, please enter an integer.")
    return set_bits

# This function prints the elements of a set.
def print_set(set_bits):
    return '{' + ', '.join(str(bit) for bit in range(10) if is_set(set_bits, bit)) + '}'

# Main program wrapped in a loop
def main():
    print("\nCS 2130 - Computational Structures Kevin Bell")
    print("This program reads in the values of two sets and displays the results of several operations on the sets.")
    while True:
        try:
            set_a = read_set("\nPlease enter the number of elements in set A: ")
            set_b = read_set("\nPlease enter the number of elements in set B: ")

            print(f"\nInput Sets\nSet A = {print_set(set_a)}\nSet B = {print_set(set_b)}")
            print(f"\nComplement of A = {print_set(complement(set_a))}")
            print(f"Union of A and B = {print_set(union(set_a, set_b))}")
            print(f"Intersection of A and B = {print_set(intersection(set_a, set_b))}")
            print(f"Difference of A and B = {print_set(difference(set_a, set_b))}")
            print(f"Symmetric Difference of A and B = {print_set(symmetric_difference(set_a, set_b))}\n")

            # Ask the user if they want to perform another operation
            continue_prompt = input("Would you like to perform another operation? (yes/no): ").lower()
            if continue_prompt not in ['yes', 'y']:
                break
        except ValueError as e:
            print(f"\nAn error occurred: {e}\n")

if __name__ == "__main__":
    main()