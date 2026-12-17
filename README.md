# Python DSA Practice

A collection of beginner-friendly Data Structures and Algorithms (DSA) practice programs written in Python.

## Problems

| File | Problem | Key Concept |
|---|---|---|
| `anagram.py` | Check whether two strings are anagrams | Sorting and string comparison |
| `arr_sum.py` | Calculate the sum of an array | Looping and accumulation |
| `binary_search.py` | Search for a target in a sorted array | Binary search |
| `character_freq.py` | Count the frequency of each character | Dictionaries |
| `check_palindrome.py` | Check whether a string is a palindrome | String traversal |
| `count_vowels.py` | Count vowels and consonants | String methods and conditions |
| `largest_num.py` | Find the largest and second-largest numbers | Array traversal |
| `linear_search.py` | Find a target and print its index | Linear search |
| `pr.py` | Count even and odd numbers | Modulo operator |
| `remove_duplicate.py` | Remove duplicate values from an array | Lists and membership |
| `reverse_arr.py` | Reverse an array in place | Two-pointer technique |
| `reverse_string.py` | Reverse a string | Character traversal |
| `smallest_num.py` | Find the smallest and second-smallest numbers | Array traversal |
| `target_element.py` | Find the index of a target element | Linear search |

## Recursion

| File | Problem |
|---|---|
| `recursion/1.py` | Print numbers from 1 to `n` in ascending order |
| `recursion/factorial` | Calculate the factorial of a number |
| `recursion/fibonacci.py` | Calculate a Fibonacci number |
| `recursion/numbers.py` | Print numbers from 1 to `n` using recursion |
| `recursion/reverseString.py` | Reverse a string using recursion |
| `recursion/sumOfN.py` | Calculate the sum of numbers from 1 to `n` |

## Requirements

- Python 3.8 or later
- No third-party packages

## Getting Started

Clone or download the repository, open a terminal in the project folder, and run a script:

```powershell
python anagram.py
```

More examples:

```powershell
python reverse_arr.py
python target_element.py
python character_freq.py
python binary_search.py
python recursion/fibonacci.py
```

## Project Structure

```text
python_DSA_cognizant/
├── anagram.py
├── arr_sum.py
├── binary_search.py
├── character_freq.py
├── check_palindrome.py
├── count_vowels.py
├── largest_num.py
├── linear_search.py
├── pr.py
├── remove_duplicate.py
├── reverse.py
├── reverse_arr.py
├── reverse_string.py
├── smallest_num.py
├── target_element.py
├── recursion/
│   ├── 1.py
│   ├── factorial
│   ├── fibonacci.py
│   ├── numbers.py
│   ├── reverseString.py
│   └── sumOfN.py
└── README.md
```

## Learning Goals

- Understand basic Python syntax and loops
- Improve problem-solving and logical thinking
- Learn common array and string operations
- Practice searching and recursion
- Analyze time and space complexity
- Improve code by testing different approaches

## Complexity Overview

Many array and string solutions use a single linear scan:

- **Linear search:** `O(n)` time
- **Binary search:** `O(log n)` time
- **Most linear traversals:** `O(n)` time
- **Space complexity:** usually `O(1)` or `O(n)`, depending on extra storage

Sorting-based solutions, such as `anagram.py`, add sorting complexity.

## Contributing

This repository is intended for personal practice. You can improve it by:

1. Adding comments to explain each approach.
2. Converting fixed inputs into user input.
3. Adding edge-case handling.
4. Creating test cases for each problem.
5. Reimplementing solutions with a different algorithm.
