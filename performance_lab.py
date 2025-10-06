# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    # Your code here
    if not numbers:
        return None
    
    frequency = {}
    max_count = 0
    most_common = numbers[0]

    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
        if frequency[num] > max_count:
            max_count = frequency[num]
            most_common = num

    return most_common

print(most_frequent([1, 3, 2, 3, 4, 1, 3])) #Should print 3

"""
Time and Space Analysis for problem 1:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? It allowed me to count occurrences in a single pass with average time while also keeping track of the frequency of the numbers in the input.
- Could it be optimized? In my opinion, time complexity seems to be optimized already.
"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    # Your code here
    seen = set()
    result = [] #This will be the final list without duplicates

    for num in nums: #Will add numbers if they haven't already been seen
        if num not in seen:
            seen.add(num)
            result.append(num)

    return result

print(remove_duplicates([4, 5, 4, 6, 5, 7])) #Should print [4, 5, 6, 7]

"""
Time and Space Analysis for problem 2:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? This approach allowed average-time checks for the duplicates, with a straight forward pass. Resulting list preserved the original order of the numbers.
- Could it be optimized? In my opinion, time complexity seems to be optimized already.
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    # Your code here
    seen = set() #Stores what has already been seen
    pairs = set() #Stores unique pairs

    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.add(tuple(sorted((num, complement)))) #This will make things like (2, 3) or (3, 2) the same
        seen.add(num)

    return list(pairs)

print(find_pairs([1, 2, 3, 4], 5)) #Should print [(1, 4), (2, 3)]

"""
Time and Space Analysis for problem 3:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? This approach allows for the pairs to be stored and esures uniqueness, in a valid/efficient way.
- Could it be optimized? Time complexity is optimezed for the unsorted data, it would need a different optimization technique if it was sorted.
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n):
    # Your code here
    capacity = 2
    current_list = [None] * capacity
    size = 0 

    for i in range(1, n + 1):
        if size == capacity: #Getting ready to resize/double
            print(f"Resizing: Current capacity {capacity}, doubling to {capacity * 2}")
            new_list = [None] * (capacity * 2) 
            for j in range(size):
                new_list[j] = current_list[j]
            current_list = new_list
            capacity *= 2

        # Adding the new element
        current_list[size] = i
        size += 1

    print("Final list:", current_list[:size])

#Example
add_n_items(6)

"""
Time and Space Analysis for problem 4:
- When do resizes happen? Resizes occure because the number of elements have reached the capacity.
- What is the worst-case for a single append? The worst-case is when all exisiting elements have to be reinserted to large lists.
- What is the amortized time per append overall? Amortized time per append would be O(1).
- Space complexity: O(n)
- Why does doubling reduce the cost overall? The doublings increase the capacity; ensures the average cost of each append stays constant.
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    # Your code here
    result = []
    total = 0
    for num in nums:
        total += num #Adds current numbers to the running total
        result.append(total) #Will store the running total
    return result

print(running_total([1, 2, 3, 4])) #Should print [1, 3, 6, 10]

"""
Time and Space Analysis for problem 5:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? This is the best approach because each element/input is processed once using efficient algorithms to find the running total.
- Could it be optimized? Time complexity seems to be optimized already.
"""

"""
Optimizing Question of Choosing
Question #2

def remove_duplicates(nums):
    return list(dict.fromkeys(nums))

This optimizes performance by having a still O(n) time, because the input will be iterated once. 
It also optimizes space (O(n)) by using slightly less memory by using a dictionary instead of a set/list
"""
