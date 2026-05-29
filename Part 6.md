## Key Analysis Answers

### 1. Do experimental results match theoretical complexity?
**Yes**, with some constants factor differences. O(n log n) algorithms clearly outperform O(n²) on large inputs. Quicksort's worst-case O(n²) on sorted data is empirically observable.

### 2. Which algorithm performs best in practice?
**Quicksort with random pivot** for random data, **Insertion sort** for small or nearly-sorted data.

### 3. Impact of input data?
Sorted data helps Bubble/Insertion (O(n)) but hurts first-pivot quicksort (O(n²)). Random data gives predictable performance.

### 4. Which algorithms use the most memory?
**Merge sort** (O(n) auxiliary space), followed by recursive quicksort (O(log n) stack).

### 5. Differences between theory and practice?
Constant factors, recursion overhead, Python's list operations, memory allocation costs.

### 6. Best/average/worst cases identified above.

### 7. Pivot choice influence:
First-element pivot fails on sorted data (maximum recursion depth = n). Random pivot provides balanced recursion and expected O(n log n) for all inputs.

### Entropy insights:
- Random quicksort shows highest entropy among all algorithms
- Low entropy indicates predictable, structured execution
- Entropy correlates with but doesn't equal performance
- Helps distinguish best-case (low entropy) from worst-case (high entropy in certain metrics)