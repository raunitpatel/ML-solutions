# Add Two Numbers (Linked List)

Intermediate | dsa

### The problem

Two non-negative integers are stored in two linked lists, one digit per node, with the **least significant digit first**. So `342` is the list `2 -> 4 -> 3`. Add the two numbers and return the sum as a linked list in the same format.

Implement `solve(l1, l2)`. The `ListNode` class and the signature are already in the editor; do not change `ListNode`.

### Examples

`342 + 465 = 807`: `solve(2->4->3, 5->6->4)` returns `7->0->8`.

`999 + 1 = 1000`: `solve(9->9->9, 1)` returns `0->0->0->1`. The carry creates a new last node.

`0 + 0 = 0`: `solve(0, 0)` returns `0`.

### Constraints

- Each list has 1 to 5000 nodes, and every node holds a digit `0` to `9`.
- There are no leading zeros, except for the number `0` itself.
- The lists can have different lengths.
- Do not convert the lists to Python integers. Add digit by digit with a carry, as you would on paper.

### Hints

<details>
<summary>Hint 1</summary>

Walk both lists together. At each step add the two digits (use `0` for a list that has ended) plus the carry from the previous step.

</details>

<details>
<summary>Hint 2</summary>

The new digit is `total % 10` and the new carry is `total // 10`. Keep going while either list has nodes left **or** the carry is not zero, otherwise `999 + 1` loses its last digit.

</details>
