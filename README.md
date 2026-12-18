# Python DSA Practice

A collection of beginner-friendly Data Structures and Algorithms exercises implemented in Python. The repository is organized by topic and includes standalone array, string, search, and recursion problems.

## Getting Started

### Requirements

- Python 3.8 or later
- No third-party packages

Clone or download the repository, open a terminal in the project folder, and run any script:

```powershell
python anagram.py
python binary_search.py
python recursion/fibonacci.py
```

## Core Problems

| File | Problem | Key concept |
|---|---|---|
| `anagram.py` | Check whether two strings are anagrams | Sorting |
| `arr_sum.py` | Calculate the sum of an array | Accumulation |
| `binary_search.py` | Search for a target in a sorted array | Binary search |
| `character_freq.py` | Count the frequency of each character | Dictionaries |
| `check_palindrome.py` | Check whether a string is a palindrome | String traversal |
| `count_vowels.py` | Count vowels and consonants | String methods |
| `largest_num.py` | Find the largest and second-largest numbers | Array traversal |
| `linear_search.py` | Find a target and print its index | Linear search |
| `pr.py` | Count even and odd numbers | Modulo operator |
| `remove_duplicate.py` | Remove duplicate values from an array | Lists and membership |
| `reverse_arr.py` | Reverse an array | Two-pointer technique |
| `reverse_string.py` | Reverse a string | Character traversal |
| `smallest_num.py` | Find the smallest and second-smallest numbers | Array traversal |
| `target_element.py` | Find the index of a target element | Linear search |

## Practice Questions

The `Questions/` folder contains additional Leet-style exercises:

| File | Problem | Key concept |
|---|---|---|
| `Questions/containsDuplicate.py` | Check whether an array contains a duplicate | Hash set |
| `Questions/moveZeros.py` | Move zeroes to the end of an array | Two-pointer technique |
| `Questions/palindrome.py` | Check for a case-insensitive alphanumeric palindrome | Two pointers |
| `Questions/removeDuplicate.py` | Remove duplicates from a sorted array | In-place traversal |
| `Questions/reverseStr.py` | Reverse a character array in place | Two pointers |
| `Questions/runningSum.py` | Build the running sum of an array | In-place accumulation |
| `Questions/twoSum.py` | Find two indices whose values add to a target | Nested search |

Example:

```powershell
python Questions/runningSum.py
python Questions/twoSum.py
```

## Recursion

| File | Problem |
|---|---|
| `recursion/1.py` | Print numbers from 1 to `n` |
| `recursion/factorial` | Calculate the factorial of a number |
| `recursion/fibonacci.py` | Calculate a Fibonacci number |
| `recursion/numbers.py` | Print numbers from 1 to `n` in ascending order |
| `recursion/reverseString.py` | Reverse a string using recursion |
| `recursion/sumOfN.py` | Calculate the sum of numbers from 1 to `n` |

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
├── reverse_arr.py
├── reverse_string.py
├── smallest_num.py
├── target_element.py
├── Questions/
│   ├── containsDuplicate.py
│   ├── moveZeros.py
│   ├── palindrome.py
│   ├── removeDuplicate.py
│   ├── reverseStr.py
│   ├── runningSum.py
│   └── twoSum.py
├── recursion/
│   ├── 1.py
│   ├── factorial
│   ├── fibonacci.py
│   ├── numbers.py
│   ├── reverseString.py
│   └── sumOfN.py
└── README.md
```

## Complexity Notes

- **Linear search:** `O(n)` time
- **Binary search:** `O(log n)` time
- **Most array and string traversals:** `O(n)` time
- **Sorting-based solutions:** sorting complexity plus their remaining work
- **Extra space:** varies by solution, with many using `O(1)` and others using `O(n)`

## Learning Goals

- Practice Python syntax and control flow
- Build confidence with arrays and strings
- Understand common searching and sorting concepts
- Learn recursion and two-pointer techniques
- Analyze time and space complexity
- Improve solutions by handling edge cases and testing multiple approaches

## Contributing

This is a personal practice repository. Suggested improvements include:

1. Replace fixed sample inputs with interactive input.
2. Add comments explaining non-obvious logic.
3. Handle empty arrays and invalid inputs.
4. Add unit tests for normal and edge cases.
5. Reimplement solutions using alternative approaches.
