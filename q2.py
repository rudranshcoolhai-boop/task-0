def process_list(numbers):
    # 1. Create a copy of the input list
    new_list = numbers.copy()
    
    # 2. Remove all negative numbers using .remove()
    # We loop through the original list to safely find negatives 
    # and remove them from the new copied list.
    for num in numbers:
        if num < 0:
            new_list.remove(num)
            
    # 3. Append 0 to the list
    new_list.append(0)
    
    # 4. Sort the list in ascending order
    new_list.sort()
    
    # 5. Return the modified list
    return new_list

if __name__ == "__main__":
    # Example provided in the PDF
    original = [5, -2, 8, -1, 3]
    result = process_list(original)
    print("Original:", original)
    print("Result:", result)
