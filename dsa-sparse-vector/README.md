# Sparse Vector Multiplication

Advanced | dsa

### The problem

A **sparse** vector is mostly zeros: a user's ratings for a million products, a bag-of-words for a document, the weights of a pruned neural network. Storing every zero wastes memory, and multiplying every zero wastes time.

Implement the class `SparseVector`. The class and signatures are already in the editor.

- `SparseVector(nums)`: build a vector from the full list `nums` (zeros included).
- `dot(other)`: return the dot product of this vector and `other`, another `SparseVector` of the **same length**.

### Examples

```python
a = SparseVector([1, 0, 0, 2, 3])
b = SparseVector([0, 3, 0, 4, 0])
a.dot(b)    # 8   (only index 3 is non-zero in both: 2 * 4)
```

```python
SparseVector([0, 0, 0]).dot(SparseVector([1, 2, 3]))    # 0
```

### Constraints

- `1 <= len(nums) <= 2 000 000`. Both vectors in a `dot` call have the same length.
- Values are integers (positive, negative or zero), and the dot product fits in a Python integer.
- At most 5% of the values are non-zero in the big tests.
- `dot` must cost time proportional to the number of **non-zero** values, not to the vector length. Do not keep the full list.
- Neither vector may change when `dot` runs, and `a.dot(b) == b.dot(a)`.

### Hints

<details>
<summary>Hint 1</summary>

Store only what matters: a dictionary from index to value, for the non-zero entries.

</details>

<details>
<summary>Hint 2</summary>

To multiply, loop over the **smaller** of the two dictionaries and look each index up in the bigger one. A missing index means a zero, which contributes nothing.

</details>
