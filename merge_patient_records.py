"""
File: merge_patient_records.py
Author: Keona Truitt
Course: AD 325
Description:
This program merges two sorted linked lists of patient records.
The records are sorted by SSN.
"""

class PatientRecord:
    def __init__(self, ssn, age, full_name):
        self.ssn = ssn
        self.age = age
        self.full_name = full_name

    def __str__(self):
        return f"SSN: {self.ssn}, Age: {self.age}, Full Name: {self.full_name}"


class Node:
    def __init__(self, patient):
        self.patient = patient
        self.next = None


class PatientLinkedList:
    def __init__(self):
        self.head = None

    def append(self, patient):
        new_node = Node(patient)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        if current is None:
            print("No patient records in the list.")
            return

        while current is not None:
            print(current.patient)
            current = current.next

    def to_list(self):
        records = []
        current = self.head

        while current is not None:
            records.append(current.patient.ssn)
            current = current.next

        return records


def merge_sorted_patient_lists(head1, head2):
    dummy = Node(PatientRecord(0, 0, "Dummy"))
    current = dummy

    while head1 is not None and head2 is not None:
        if head1.patient.ssn <= head2.patient.ssn:
            current.next = head1
            head1 = head1.next
        else:
            current.next = head2
            head2 = head2.next

        current = current.next

    if head1 is not None:
        current.next = head1

    if head2 is not None:
        current.next = head2

    return dummy.next


# Examples
if __name__ == "__main__":
    healthmerge = PatientLinkedList()
    careplus = PatientLinkedList()

    healthmerge.append(PatientRecord(1111, 42, "Patient A"))
    healthmerge.append(PatientRecord(3333, 55, "Patient C"))
    healthmerge.append(PatientRecord(5555, 61, "Patient E"))

    careplus.append(PatientRecord(2222, 36, "Patient B"))
    careplus.append(PatientRecord(3333, 55, "Patient C Duplicate"))
    careplus.append(PatientRecord(4444, 29, "Patient D"))

    print("HealthMerge Records:")
    healthmerge.display()

    print("\nCarePlus Records:")
    careplus.display()

    merged = PatientLinkedList()
    merged.head = merge_sorted_patient_lists(healthmerge.head, careplus.head)

    print("\nMerged Patient Records:")
    merged.display()
