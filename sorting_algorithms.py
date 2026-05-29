import random
import time
import tracemalloc
from typing import Callable, Dict, List, Tuple, Any
import sys
sys.setrecursionlimit(10**6)


# ============================================================================
# PART 1 - Sorting Algorithms
# ============================================================================

def bubble_sort(arr: List[int]) -> List[int]:
    """
    Bubble sort algorithm.
    Time complexity: O(n^2) average/worst, O(n) best
    Space complexity: O(1)
    """
    result = arr.copy()
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def insertion_sort(arr: List[int]) -> List[int]:
    """
    Insertion sort algorithm.
    Time complexity: O(n^2) average/worst, O(n) best
    Space complexity: O(1)
    """
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def merge_sort(arr: List[int]) -> List[int]:
    """
    Merge sort algorithm.
    Time complexity: O(n log n) all cases
    Space complexity: O(n)
    """
    if len(arr) <= 1:
        return arr.copy()
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return _merge(left, right)


def _merge(left: List[int], right: List[int]) -> List[int]:
    """Helper function to merge two sorted lists."""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quicksort(arr: List[int]) -> List[int]:
    """
    Quicksort algorithm with pivot = first element.
    Time complexity: O(n log n) average, O(n^2) worst
    Space complexity: O(log n) average, O(n) worst
    """
    if len(arr) <= 1:
        return arr.copy()
    
    pivot = arr[0]
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]
    
    return quicksort(left) + [pivot] + quicksort(right)


def quicksort_random(arr: List[int]) -> List[int]:
    """
    Quicksort algorithm with random pivot.
    Time complexity: O(n log n) expected
    Space complexity: O(log n) expected
    """
    if len(arr) <= 1:
        return arr.copy()
    
    pivot_idx = random.randint(0, len(arr) - 1)
    pivot = arr[pivot_idx]
    
    left = [x for i, x in enumerate(arr) if i != pivot_idx and x <= pivot]
    right = [x for i, x in enumerate(arr) if i != pivot_idx and x > pivot]
    
    return quicksort_random(left) + [pivot] + quicksort_random(right)


# ============================================================================
# PART 2 - Data Generation
# ============================================================================

def generate_data(n: int, case: str) -> List[int]:
    """
    Generate datasets of size n with different characteristics.
    
    case ∈ {"random", "sorted", "reversed", "almost"}
    """
    if case == "random":
        return [random.randint(0, n * 10) for _ in range(n)]
    
    elif case == "sorted":
        return list(range(n))
    
    elif case == "reversed":
        return list(range(n - 1, -1, -1))
    
    elif case == "almost":
        # Mostly sorted with small perturbations (swap ~5% of adjacent pairs)
        data = list(range(n))
        perturbations = max(1, n // 20)
        for _ in range(perturbations):
            i = random.randint(0, n - 2)
            data[i], data[i + 1] = data[i + 1], data[i]
        return data
    
    else:
        raise ValueError(f"Unknown case: {case}")


# ============================================================================
# PART 3 - Time Measurement
# ============================================================================

def benchmark_time(
    sort_func: Callable,
    data: List[int],
    repeat: int = 5
) -> float:
    """
    Returns the median execution time in seconds.
    """
    times = []
    
    for _ in range(repeat):
        data_copy = data.copy()
        start = time.perf_counter()
        sort_func(data_copy)
        end = time.perf_counter()
        times.append(end - start)
    
    times.sort()
    return times[len(times) // 2]


# ============================================================================
# PART 4 - Memory Measurement
# ============================================================================

def benchmark_memory(
    sort_func: Callable,
    data: List[int]
) -> int:
    """
    Returns peak memory usage in bytes.
    """
    tracemalloc.start()
    
    data_copy = data.copy()
    result = sort_func(data_copy)
    
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    # Return peak memory (garbage collect the result to avoid memory leak)
    del result
    return peak


# ============================================================================
# PART 5 - Visualization
# ============================================================================

def plot_results(
    sizes: List[int],
    results: Dict[str, List[float]],
    title: str,
    ylabel: str
) -> None:
    """
    Plot experimental results.
    Requires matplotlib.
    """
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed. Install with: pip install matplotlib")
        print(f"Would plot {title} with ylabel={ylabel}")
        return
    
    plt.figure(figsize=(10, 6))
    
    for label, values in results.items():
        plt.plot(sizes, values, marker='o', label=label, linewidth=2)
    
    plt.xlabel('Input Size (n)', fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    plt.title(title, fontsize=14)
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    
    # Use logarithmic scales when appropriate
    if max(sizes) / min(sizes) > 100:
        plt.xscale('log')
    if max(values) / min(min(v) for v in results.values()) > 1000:
        plt.yscale('log')
    
    plt.tight_layout()
    plt.savefig(f"{title.replace(' ', '_').lower()}.png", dpi=150)
    plt.show()


# ============================================================================
# PART 7 - Dynamic Instrumentation
# ============================================================================

def bubble_sort_instrumented(arr: List[int]) -> Tuple[List[int], Dict[str, int]]:
    """Bubble sort with execution counters."""
    counters = {
        'comparisons': 0,
        'swaps': 0,
        'loop_iterations': 0,
        'branch_true': 0,
        'branch_false': 0
    }
    
    result = arr.copy()
    n = len(result)
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            counters['loop_iterations'] += 1
            counters['comparisons'] += 1
            
            if result[j] > result[j + 1]:
                counters['branch_true'] += 1
                result[j], result[j + 1] = result[j + 1], result[j]
                counters['swaps'] += 1
                swapped = True
            else:
                counters['branch_false'] += 1
        
        if not swapped:
            break
    
    return result, counters


def insertion_sort_instrumented(arr: List[int]) -> Tuple[List[int], Dict[str, int]]:
    """Insertion sort with execution counters."""
    counters = {
        'comparisons': 0,
        'shifts': 0,
        'loop_iterations': 0,
        'branch_true': 0,
        'branch_false': 0
    }
    
    result = arr.copy()
    
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        counters['loop_iterations'] += 1
        
        while j >= 0 and result[j] > key:
            counters['comparisons'] += 1
            counters['branch_true'] += 1
            result[j + 1] = result[j]
            counters['shifts'] += 1
            j -= 1
        
        if j >= 0:
            counters['comparisons'] += 1
            counters['branch_false'] += 1
        
        result[j + 1] = key
    
    return result, counters


def merge_sort_instrumented(arr: List[int]) -> Tuple[List[int], Dict[str, int]]:
    """Merge sort with execution counters."""
    counters = {
        'comparisons': 0,
        'merges': 0,
        'recursive_calls': 0,
        'max_recursion_depth': 0
    }
    
    def _merge_sort_rec(arr, depth=0):
        counters['recursive_calls'] += 1
        counters['max_recursion_depth'] = max(counters['max_recursion_depth'], depth)
        
        if len(arr) <= 1:
            return arr.copy()
        
        mid = len(arr) // 2
        left = _merge_sort_rec(arr[:mid], depth + 1)
        right = _merge_sort_rec(arr[mid:], depth + 1)
        
        return _merge_rec(left, right)
    
    def _merge_rec(left, right):
        result = []
        i = j = 0
        counters['merges'] += 1
        
        while i < len(left) and j < len(right):
            counters['comparisons'] += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    result = _merge_sort_rec(arr)
    return result, counters


def quicksort_instrumented(arr: List[int]) -> Tuple[List[int], Dict[str, int]]:
    """Quicksort with first element pivot - with execution counters."""
    counters = {
        'comparisons': 0,
        'recursive_calls': 0,
        'max_recursion_depth': 0,
        'partition_comparisons': 0,
        'branch_true': 0,
        'branch_false': 0
    }
    
    def _quicksort_rec(data, depth=0):
        counters['recursive_calls'] += 1
        counters['max_recursion_depth'] = max(counters['max_recursion_depth'], depth)
        
        if len(data) <= 1:
            return data.copy()
        
        pivot = data[0]
        left = []
        right = []
        
        for x in data[1:]:
            counters['comparisons'] += 1
            counters['partition_comparisons'] += 1
            if x <= pivot:
                counters['branch_true'] += 1
                left.append(x)
            else:
                counters['branch_false'] += 1
                right.append(x)
        
        return _quicksort_rec(left, depth + 1) + [pivot] + _quicksort_rec(right, depth + 1)
    
    result = _quicksort_rec(arr)
    return result, counters


def quicksort_random_instrumented(arr: List[int]) -> Tuple[List[int], Dict[str, int]]:
    """Quicksort with random pivot - with execution counters."""
    counters = {
        'comparisons': 0,
        'recursive_calls': 0,
        'max_recursion_depth': 0,
        'partition_comparisons': 0,
        'branch_true': 0,
        'branch_false': 0
    }
    
    def _quicksort_rec(data, depth=0):
        counters['recursive_calls'] += 1
        counters['max_recursion_depth'] = max(counters['max_recursion_depth'], depth)
        
        if len(data) <= 1:
            return data.copy()
        
        pivot_idx = random.randint(0, len(data) - 1)
        pivot = data[pivot_idx]
        
        left = []
        right = []
        
        for i, x in enumerate(data):
            if i == pivot_idx:
                continue
            counters['comparisons'] += 1
            counters['partition_comparisons'] += 1
            if x <= pivot:
                counters['branch_true'] += 1
                left.append(x)
            else:
                counters['branch_false'] += 1
                right.append(x)
        
        return _quicksort_rec(left, depth + 1) + [pivot] + _quicksort_rec(right, depth + 1)
    
    result = _quicksort_rec(arr)
    return result, counters


def plot_structure_metrics(
    sizes: List[int],
    metrics: Dict[str, List[int]],
    title: str
) -> None:
    """Plot structural metrics from instrumentation."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print(f"Would plot {title} with metrics: {list(metrics.keys())}")
        return
    
    plt.figure(figsize=(12, 8))
    
    for label, values in metrics.items():
        plt.plot(sizes, values, marker='o', label=label, linewidth=2)
    
    plt.xlabel('Input Size (n)', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.title(title, fontsize=14)
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    
    if max(sizes) / min(sizes) > 100:
        plt.xscale('log')
    if max(values) / min(v for v in metrics.values() if min(v) > 0) > 1000:
        plt.yscale('log')
    
    plt.tight_layout()
    plt.savefig(f"{title.replace(' ', '_').lower()}.png", dpi=150)
    plt.show()


# ============================================================================
# PART 8 - Entropy Computation
# ============================================================================

def compute_entropy(counters: Dict[str, int]) -> float:
    """
    Computes entropy from execution counters.
    H = Σ p_i * log(1/p_i)
    """
    import math
    
    if not counters:
        return 0.0
    
    total = sum(counters.values())
    if total == 0:
        return 0.0
    
    entropy = 0.0
    for count in counters.values():
        if count > 0:
            p = count / total
            entropy += p * math.log2(1 / p)
    
    return entropy


def plot_entropy(
    sizes: List[int],
    entropies: Dict[str, List[float]],
    title: str
) -> None:
    """Plot entropy results."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print(f"Would plot {title} with entropies: {list(entropies.keys())}")
        return
    
    plt.figure(figsize=(10, 6))
    
    for label, values in entropies.items():
        plt.plot(sizes, values, marker='o', label=label, linewidth=2)
    
    plt.xlabel('Input Size (n)', fontsize=12)
    plt.ylabel('Entropy (bits)', fontsize=12)
    plt.title(title, fontsize=14)
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    
    if max(sizes) / min(sizes) > 100:
        plt.xscale('log')
    
    plt.tight_layout()
    plt.savefig(f"{title.replace(' ', '_').lower()}.png", dpi=150)
    plt.show()


# ============================================================================
# Main Experiment Runner
# ============================================================================

def run_complete_analysis():
    """Run the complete experimental analysis."""
    
    # Define algorithms to test
    algorithms = {
        'Bubble Sort': bubble_sort,
        'Insertion Sort': insertion_sort,
        'Merge Sort': merge_sort,
        'Quicksort (First)': quicksort,
        'Quicksort (Random)': quicksort_random
    }
    
    instrumented_algorithms = {
        'Bubble Sort': bubble_sort_instrumented,
        'Insertion Sort': insertion_sort_instrumented,
        'Merge Sort': merge_sort_instrumented,
        'Quicksort (First)': quicksort_instrumented,
        'Quicksort (Random)': quicksort_random_instrumented
    }
    
    # Define sizes
    sizes = [100, 500, 1000, 2000, 5000, 10000]
    
    # Define data types
    data_types = ['random', 'sorted', 'reversed', 'almost']
    
    # Results storage
    time_results = {dt: {alg: [] for alg in algorithms} for dt in data_types}
    memory_results = {dt: {alg: [] for alg in algorithms} for dt in data_types}
    entropy_results = {dt: {alg: [] for alg in algorithms} for dt in data_types}
    structure_results = {dt: {alg: {} for alg in instrumented_algorithms} for dt in data_types}
    
    print("=" * 70)
    print("EXPERIMENTAL ANALYSIS OF SORTING ALGORITHMS")
    print("=" * 70)
    
    # Run experiments
    for dt in data_types:
        print(f"\n--- Data Type: {dt.upper()} ---")
        
        for size in sizes:
            print(f"  Size: {size}")
            data = generate_data(size, dt)
            
            for alg_name, alg_func in algorithms.items():
                # Time benchmark
                time_median = benchmark_time(alg_func, data, repeat=3)
                time_results[dt][alg_name].append(time_median)
                
                # Memory benchmark
                mem_peak = benchmark_memory(alg_func, data)
                memory_results[dt][alg_name].append(mem_peak)
            
            # Instrumented analysis for entropy
            for alg_name, inst_func in instrumented_algorithms.items():
                _, counters = inst_func(data.copy())
                entropy = compute_entropy(counters)
                entropy_results[dt][alg_name].append(entropy)
                
                # Store structure metrics for first size point
                if size == sizes[0]:
                    structure_results[dt][alg_name] = counters
    
    print("\n" + "=" * 70)
    print("GENERATING PLOTS")
    print("=" * 70)
    
    # Plot time results
    for dt in data_types:
        plot_results(
            sizes,
            {alg: time_results[dt][alg] for alg in algorithms},
            f"Time Complexity - {dt.capitalize()} Data",
            "Time (seconds)"
        )
    
    # Plot memory results
    for dt in data_types:
        plot_results(
            sizes,
            {alg: memory_results[dt][alg] for alg in algorithms},
            f"Memory Usage - {dt.capitalize()} Data",
            "Memory (bytes)"
        )
    
    # Plot entropy results
    for dt in data_types:
        plot_entropy(
            sizes,
            {alg: entropy_results[dt][alg] for alg in algorithms},
            f"Execution Entropy - {dt.capitalize()} Data"
        )
    
    # Print summary tables
    print("\n" + "=" * 70)
    print("SUMMARY RESULTS (size = 10000)")
    print("=" * 70)
    
    for dt in data_types:
        print(f"\n--- {dt.upper()} DATA (n=10000) ---")
        print(f"{'Algorithm':<20} {'Time (s)':<12} {'Memory (bytes)':<15} {'Entropy (bits)':<15}")
        print("-" * 65)
        
        for alg_name in algorithms:
            time_val = time_results[dt][alg_name][-1] if time_results[dt][alg_name] else 0
            mem_val = memory_results[dt][alg_name][-1] if memory_results[dt][alg_name] else 0
            ent_val = entropy_results[dt][alg_name][-1] if entropy_results[dt][alg_name] else 0
            
            print(f"{alg_name:<20} {time_val:<12.6f} {mem_val:<15,.0f} {ent_val:<15.4f}")
    
    # Print instrumentation results
    print("\n" + "=" * 70)
    print("STRUCTURAL INSTRUMENTATION (size = 100, random data)")
    print("=" * 70)
    
    for dt in data_types:
        print(f"\n--- {dt.upper()} DATA ---")
        for alg_name, counters in structure_results[dt].items():
            if counters:
                print(f"\n  {alg_name}:")
                for key, value in counters.items():
                    print(f"    {key}: {value}")


# ============================================================================
# Extended Analysis Functions
# ============================================================================

def analyze_complexity_regimes():
    """
    Identify best/average/worst cases for each algorithm.
    """
    analysis = {
        'Bubble Sort': {
            'best': 'sorted - O(n), minimal swaps',
            'average': 'random - O(n²)',
            'worst': 'reversed - O(n²), maximum swaps'
        },
        'Insertion Sort': {
            'best': 'sorted - O(n), one comparison per element',
            'average': 'random - O(n²)',
            'worst': 'reversed - O(n²), maximum shifts'
        },
        'Merge Sort': {
            'best': 'all cases - O(n log n)',
            'average': 'all cases - O(n log n)',
            'worst': 'all cases - O(n log n)'
        },
        'Quicksort (First)': {
            'best': 'random/balanced - O(n log n)',
            'average': 'random - O(n log n)',
            'worst': 'sorted/reversed - O(n²), pivot always extreme'
        },
        'Quicksort (Random)': {
            'best': 'all cases - O(n log n) expected',
            'average': 'random - O(n log n)',
            'worst': 'highly unlikely - O(n²) with pathological randomness'
        }
    }
    
    print("\n" + "=" * 70)
    print("COMPLEXITY REGIMES ANALYSIS")
    print("=" * 70)
    
    for alg, regimes in analysis.items():
        print(f"\n{alg}:")
        print(f"  Best case:   {regimes['best']}")
        print(f"  Average case: {regimes['average']}")
        print(f"  Worst case:  {regimes['worst']}")
    
    return analysis


def analyze_pivot_influence():
    """
    Analyze how pivot choice influences quicksort performance.
    """
    print("\n" + "=" * 70)
    print("QUICKSORT PIVOT INFLUENCE ANALYSIS")
    print("=" * 70)
    
    analysis = """
    First-element pivot:
        - Simple and fast to select
        - Degrades to O(n²) on already sorted data
        - Maximum recursion depth = n on sorted/reversed
        - Poor choice for real-world data (often partially sorted)
    
    Random pivot:
        - Expected O(n log n) for all inputs
        - Probability of worst-case is extremely low
        - Slight overhead for random number generation
        - Better balanced recursion depth (expected O(log n))
        - More robust for adversarial inputs
    
    Recommended pivot strategies:
        1. Median-of-three: selects median of first, middle, last
        2. Random pivot: simple and effective
        3. Tukey's ninther: median of three medians for large inputs
    """
    
    print(analysis)
    
    # Generate example comparison
    sizes = [100, 500, 1000, 2000, 5000]
    
    print("\nExpected behavior on sorted data:")
    print(f"{'Size':<10} {'First-pivot (s)':<20} {'Random-pivot (s)':<20}")
    print("-" * 50)
    
    for n in sizes:
        data = generate_data(n, 'sorted')
        t1 = benchmark_time(quicksort, data, repeat=3)
        t2 = benchmark_time(quicksort_random, data, repeat=3)
        print(f"{n:<10} {t1:<20.6f} {t2:<20.6f}")


if __name__ == "__main__":
    # Run complete analysis
    run_complete_analysis()
    
    # Additional analyses
    analyze_complexity_regimes()
    analyze_pivot_influence()
    
    print("\n" + "=" * 70)
    print("ANALYSIS COMPLETE")
    print("=" * 70)