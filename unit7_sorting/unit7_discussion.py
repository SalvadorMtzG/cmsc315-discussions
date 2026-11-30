"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    list_copy = lst.copy()
    length = len(list_copy)

    # Outer loop is for passes through the list
    for i in range(length):
        swap = False

        # Inner loop compares neighbor elements and the if statements swaps them
        for j in range(0, length - i - 1):
            if list_copy[j] > list_copy[j + 1]:
                # Swap out-of-order neighboring values
                list_copy[j], list_copy[j + 1] = list_copy[j + 1], list_copy[j]
                swap = True

        # If there aren't any swaps in the inner loop, swap stays false and we break
        if not swap:
            break

    return list_copy


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Lists with 1 value are sorted
    if len(lst) <= 1:
        return lst.copy()

    # Divide the list in 2
    mid = len(lst) // 2
    left_half = merge_sort(lst[:mid])
    right_half = merge_sort(lst[mid:])

    # Combine 2 halves
    return merge(left_half, right_half)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    merged = []
    i = 0
    j = 0

    # We compare values and insert the smaller value
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    list = [9, 1, 3, 5, 2, 8, 4]
    print(f"Original list: {list}")
    print(f"List after bubble sort: {bubble_sort(list)}")
    print(f"Original list: {list}")
    print(f"List after merge sort: {merge_sort(list)}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    list2 = [22, 57, 91, 15, 14, 74, 18]
    print(f"Original list: {list2}")
    print(f"List after bubble sort: {bubble_sort(list2)}")
    print(f"Original list: {list2}")
    print(f"List after merge sort: {merge_sort(list2)}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # In this edge test we test using an empty list
    empty_list = []
    print(f"Empty list -> Bubble: {bubble_sort(empty_list)}, Merge: {merge_sort(empty_list)}")

    # In this edge test we test using a reverse sorted list
    reverse_list = [50, 40, 40, 20, 10, 10, 5]
    print(f"Original list: {reverse_list}")
    print(f"Reverse list -> Bubble: {bubble_sort(reverse_list)}, Merge: {merge_sort(reverse_list)}")




if __name__ == "__main__":
    main()