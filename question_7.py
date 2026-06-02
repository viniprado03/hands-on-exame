def remove_duplicates_and_sort(numbers):
    unique_numbers = set(numbers) # Remove duplicates by converting the list to a set
    sorted_numbers = sorted(unique_numbers) # Sort the unique numbers
    return sorted_numbers

if __name__ == "__main__":
    numbers = [2, 20, 3, 7, 10, 4, 4, 7, 9, 12, 15, 14, 11, 10, 13, 10, 20, 16, 12, 16]

    result = remove_duplicates_and_sort(numbers)
    print("Original list: ", numbers)
    print("Sorted list without duplicates: ", result)
    