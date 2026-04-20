from flask import Flask, render_template, request
import time

app = Flask(__name__)

# ---------------- Insertion Sort ----------------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
    return arr

# ---------------- Quick Sort ----------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

# ---------------- Case Detection ----------------
def insertion_case(arr):
    if arr == sorted(arr):
        return "Best Case (O(n))"
    elif arr == sorted(arr, reverse=True):
        return "Worst Case (O(n²))"
    else:
        return "Average Case (O(n²))"

def quick_case(arr):
    # very simple heuristic
    if len(arr) <= 1:
        return "Best Case (O(n log n))"
    
    pivot = arr[len(arr)//2]
    
    left = [x for x in arr if x < pivot]
    right = [x for x in arr if x > pivot]
    
    if abs(len(left) - len(right)) <= 1:
        return "Best/Average Case (O(n log n))"
    else:
        return "Worst Case (O(n²))"

# ---------------- Route ----------------
@app.route("/", methods=["GET", "POST"])
def index():
    insertion_time = quick_time = None
    insertion_sorted = quick_sorted = None
    insertion_case_result = quick_case_result = None

    if request.method == "POST":
        numbers = request.form["numbers"]
        arr = list(map(int, numbers.split()))

        # Insertion Sort
        start = time.perf_counter()
        insertion_sorted = insertion_sort(arr.copy())
        insertion_time = round(time.perf_counter() - start, 6)
        insertion_case_result = insertion_case(arr)

        # Quick Sort
        start = time.perf_counter()
        quick_sorted = quick_sort(arr.copy())
        quick_time = round(time.perf_counter() - start, 6)
        quick_case_result = quick_case(arr)

    return render_template(
        "index.html",
        insertion_time=insertion_time,
        quick_time=quick_time,
        insertion_sorted=insertion_sorted,
        quick_sorted=quick_sorted,
        insertion_case_result=insertion_case_result,
        quick_case_result=quick_case_result
    )

if __name__ == "__main__":
    app.run(debug=True)