def main():
    # Take N as input (number of elements)
    n = int(input())
    
    # Take the N integers as input and convert them to a list
    user_input = input()
    numbers = [int(x) for x in user_input.split()]
    
    if len(numbers) == 0:
        return

    # Initialize variables with the first element
    largest = numbers[0]
    smallest = numbers[0]
    total_sum = 0
    even_count = 0
    odd_count = 0
    reversed_list = []

    # Iterate through the list manually
    for num in numbers:
        if num > largest:
            largest = num
        if num < smallest:
            smallest = num
            
        total_sum += num
        
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
            
        # Insert at the beginning to reverse the list
        reversed_list = [num] + reversed_list

    # Print results exactly as requested
    print(f"Largest: {largest}")
    print(f"Smallest: {smallest}")
    print(f"Sum: {total_sum}")
    print(f"Even count: {even_count}")
    print(f"Odd count: {odd_count}")
    
    # Format the reversed list for printing
    rev_str = " ".join(str(x) for x in reversed_list)
    print(f"Reversed: {rev_str}")

if __name__ == "__main__":
    main()
