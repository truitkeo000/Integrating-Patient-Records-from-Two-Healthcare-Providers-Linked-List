# Flowchart

Start
 |
 v
Receive head of HealthMerge list and CarePlus list
 |
 v
Create dummy node
 |
 v
Set current to dummy node
 |
 v
Are both lists not empty?
 |
 v
Compare SSN from list1 and list2
 |
 v
Is list1 SSN less than or equal to list2 SSN?
 |          |
Yes        No
 |          |
Attach      Attach
list1       list2
node        node
 |          |
Move list1  Move list2
forward     forward
 |
 v
Move current forward
 |
 v
Repeat until one list is empty
 |
 v
Attach remaining nodes from non-empty list
 |
 v
Return dummy.next as merged list head
 |
 v
End
