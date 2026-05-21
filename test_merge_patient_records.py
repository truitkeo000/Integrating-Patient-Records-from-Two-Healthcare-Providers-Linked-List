"""
File: test_merge_patient_records.py
Author: Keona Truitt
Course: AD 325
Description:
Unit tests for merging two sorted linked lists of patient records.
"""

import unittest
from merge_patient_records import PatientRecord, PatientLinkedList, merge_sorted_patient_lists


class TestMergePatientRecords(unittest.TestCase):

    def build_list(self, records):
        patient_list = PatientLinkedList()

        for ssn, age, full_name in records:
            patient_list.append(PatientRecord(ssn, age, full_name))

        return patient_list

    def get_ssns_from_head(self, head):
        ssns = []
        current = head

        while current is not None:
            ssns.append(current.patient.ssn)
            current = current.next

        return ssns

    # -------- Normal Cases --------
    def test_merge_two_sorted_lists(self):
        list1 = self.build_list([
            (1111, 42, "Patient A"),
            (3333, 55, "Patient C"),
            (5555, 61, "Patient E")
        ])

        list2 = self.build_list([
            (2222, 36, "Patient B"),
            (4444, 29, "Patient D"),
            (6666, 70, "Patient F")
        ])

        merged_head = merge_sorted_patient_lists(list1.head, list2.head)

        self.assertEqual(self.get_ssns_from_head(merged_head), [1111, 2222, 3333, 4444, 5555, 6666])

    def test_merge_with_duplicate_ssns(self):
        list1 = self.build_list([
            (1111, 42, "Patient A"),
            (3333, 55, "Patient C")
        ])

        list2 = self.build_list([
            (3333, 55, "Patient C Duplicate"),
            (4444, 29, "Patient D")
        ])

        merged_head = merge_sorted_patient_lists(list1.head, list2.head)

        self.assertEqual(self.get_ssns_from_head(merged_head), [1111, 3333, 3333, 4444])

    def test_merge_lists_of_different_lengths(self):
        list1 = self.build_list([
            (1000, 40, "Patient A")
        ])

        list2 = self.build_list([
            (2000, 50, "Patient B"),
            (3000, 60, "Patient C"),
            (4000, 70, "Patient D")
        ])

        merged_head = merge_sorted_patient_lists(list1.head, list2.head)

        self.assertEqual(self.get_ssns_from_head(merged_head), [1000, 2000, 3000, 4000])

    # -------- Edge Cases --------
    def test_first_list_empty(self):
        list1 = self.build_list([])

        list2 = self.build_list([
            (2222, 36, "Patient B"),
            (4444, 29, "Patient D")
        ])

        merged_head = merge_sorted_patient_lists(list1.head, list2.head)

        self.assertEqual(self.get_ssns_from_head(merged_head), [2222, 4444])

    def test_second_list_empty(self):
        list1 = self.build_list([
            (1111, 42, "Patient A"),
            (3333, 55, "Patient C")
        ])

        list2 = self.build_list([])

        merged_head = merge_sorted_patient_lists(list1.head, list2.head)

        self.assertEqual(self.get_ssns_from_head(merged_head), [1111, 3333])

    def test_both_lists_empty(self):
        list1 = self.build_list([])
        list2 = self.build_list([])

        merged_head = merge_sorted_patient_lists(list1.head, list2.head)

        self.assertEqual(self.get_ssns_from_head(merged_head), [])


if __name__ == "__main__":
    unittest.main()
