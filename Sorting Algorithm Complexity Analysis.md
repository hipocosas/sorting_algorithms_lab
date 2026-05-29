## Experimental Protocol

### Environment
- Python 3.9+
- Dependencies: matplotlib (for visualization)

### Methodology

#### Time Measurement
- Uses `time.perf_counter()` for high-resolution timing
- Each measurement repeated 5 times, median reported
- Tests sizes: 100, 500, 1000, 2000, 5000, 10000

#### Memory Measurement
- Uses `tracemalloc` for peak memory tracking
- Measures memory at runtime including auxiliary structures

#### Data Types Tested
- **Random**: Uniform random integers
- **Sorted**: Ascending order
- **Reversed**: Descending order  
- **Almost**: Sorted with ~5% adjacent swaps

## Results Presentation

### Time Complexity

| Algorithm | Best Case | Average Case | Worst Case |
|-----------|-----------|--------------|------------|
| Bubble Sort | O(n) | O(n²) | O(n²) |
| Insertion Sort | O(n) | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |
| Quicksort (First) | O(n log n) | O(n log n) | O(n²) |
| Quicksort (Random) | O(n log n) | O(n log n) | O(n²) rare |

### Memory Complexity

| Algorithm | Space Complexity | Peak Memory |
|-----------|-----------------|--------------|
| Bubble Sort | O(1) | Low |
| Insertion Sort | O(1) | Low |
| Merge Sort | O(n) | High |
| Quicksort (First) | O(log n) avg | Medium |
| Quicksort (Random) | O(log n) avg | Medium |

## Analysis and Discussion

### 1. Theory vs Practice
Experimental results generally match theoretical predictions:
- O(n²) algorithms show quadratic growth on random/reversed data
- O(n log n) algorithms show near-linear growth
- Merge sort's memory usage matches theoretical O(n) prediction

### 2. Best Practical Performance
For random data: **Quicksort (Random)** typically fastest
For sorted data: **Insertion Sort** excels with O(n) behavior
For memory-constrained: **Insertion Sort** or **Bubble Sort**

### 3. Input Data Impact
- **Sorted**: O(n) for Bubble/Insertion, O(n²) for first-pivot quicksort
- **Reversed**: O(n²) for quadratic algorithms
- **Almost sorted**: Near best-case for Insertion Sort

### 4. Memory Usage Ranking
1. Highest: Merge Sort (creates many temporary arrays)
2. Medium: Quicksort variants (recursion stack)
3. Lowest: Bubble Sort, Insertion Sort (in-place)

### 5. Discrepancies Explanation
- Overhead from function calls and list operations
- Python's interpreter overhead affects small n
- Memory fragmentation in practice vs theory

### 6. Complexity Regimes

**Bubble Sort:**
- Best: Sorted (O(n))
- Average: Random (O(n²))
- Worst: Reversed (O(n²))

**Insertion Sort:**
- Best: Sorted (O(n))  
- Average: Random (O(n²))
- Worst: Reversed (O(n²))

**Merge Sort:**
- Best/Average/Worst: All cases O(n log n)

**Quicksort (First):**
- Best: Random (O(n log n))
- Average: Random (O(n log n))
- Worst: Sorted/Reversed (O(n²))

**Quicksort (Random):**
- Best/Average: O(n log n) expected
- Worst: Extremely rare O(n²)

### 7. Pivot Choice Impact
First-element pivot degrades to O(n²) on sorted data. Random pivot provides expected O(n log n) performance for all inputs, making it more robust for real-world applications.

## Entropy Analysis Results

### Key Findings
- **Low entropy** (≤ 1.0): Sorted data with Bubble/Insertion sort - highly predictable execution
- **Medium entropy** (1.0-2.5): Random data with most algorithms
- **High entropy** (2.5-4.0): Reversed data with quicksort - diverse execution paths

### Entropy vs Performance
Higher entropy generally correlates with longer execution time, as more branching and recursion indicate more work.

### Deterministic vs Randomized Quicksort
Randomized quicksort shows consistently higher entropy across all input types due to unpredictable pivot selection, even on sorted data.

## Conclusion
This experimental analysis confirms theoretical complexity models while revealing practical considerations like constant factors, memory overhead, and input sensitivity. Entropy provides a novel metric for quantifying execution diversity, complementing traditional time/memory analysis.

