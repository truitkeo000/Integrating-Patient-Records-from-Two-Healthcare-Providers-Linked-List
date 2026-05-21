# Merge Patient Records

## Overview

In this project, I created a Python program that merges two sorted linked lists of patient records.

HealthMerge Inc. acquired CarePlus, and both companies already have patient records sorted by SSN. The goal is to combine both lists into one sorted list.

---

## Problem

We are given:

list1 → sorted linked list of HealthMerge patient records

list2 → sorted linked list of CarePlus patient records

The goal is to merge both linked lists into one sorted linked list by SSN.

If the same patient record appears in both lists, both records should stay in the merged list.

## Approach

I created a PatientRecord class to store patient information.

Each patient record is stored inside a Node.

The PatientLinkedList class keeps track of the head of the list and includes methods to:

- append a new patient record
- display all patient records
- convert the linked list to a Python list for testing

The merge function compares the SSN values from both lists and links the smaller SSN into the merged list.

This continues until one list is empty. Then the rest of the other list is attached to the end.

## Clarifying Questions

Before solving, I thought about:

- Are both linked lists already sorted by SSN? Assumed yes.
- Should duplicate SSNs be kept? Yes.
- Can one list be empty? Yes.
- Can both lists be empty? Yes.
- Should the merged list reuse the existing nodes? Yes.
- Should SSNs be treated as numbers? Assumed yes.

## Test Cases

I used Python’s unittest to test my code.

## Normal Cases

- Merge two sorted linked lists
- Merge lists that contain duplicate SSNs
- Merge lists with different lengths

## Edge Cases

- First list is empty
- Second list is empty
- Both lists are empty

## Time and Space Complexity

Time Complexity: O(n + m)

n is the number of records in the first linked list.

m is the number of records in the second linked list.

The merge function visits each node one time.

Space Complexity: O(1)

The merge function only uses a few extra variables and reuses the original nodes.

## Files

- merge_patient_records.py → main solution
- test_merge_patient_records.py → unit tests
- flowchart.md → simple diagram of how the algorithm works

## Notes

This problem helped me practice:

- creating classes in Python
- using linked lists
- merging two sorted lists
- keeping duplicate records
- writing unit tests
- thinking about normal cases and edge cases
