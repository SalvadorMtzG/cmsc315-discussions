# Unit 5 Discussion: Search Algorithms

## Overview

This assignment compares linear search and binary search.

## Learning Objectives

- Implement linear search
- Implement binary search
- Compare performance
- Analyze algorithm efficiency

## Requirements

1. Test both algorithms on a small dataset.
2. Test both algorithms on a large dataset.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world search scenario.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
    While working in this assignment I learned more about both linear search and binary search. I improved my 
    understanding of algorithmic efficiency by learning how a linear search goes through the elements with a 
    O(n) complexity and how a binary search cuts the search space in half multiple times which gives it a O(log n) complexity.
2. What challenges did you encounter, and how did you overcome them?
   The main challenge I encountered was handling boundary conditions, such as implementing binary search 
   pointers (low, high, and mid). I overcame this by structuring the while (low <= high) loop condition and making sure 
   that midpoints adjust properly without causing infinite loops or index out-of-bounds errors.
3. Explain when to use linear versus binary search, including tradeoffs in real-world scenarios.
   In real-world scenarios, choosing between these search methods can be critical for a project. When given a small or
   unsorted list of elements, linear search is straightforward and the best option, but if the number of elements is a 
   large one then binary search is much faster because how it reduces the search space, which reduces processing time
   and resource consumption.