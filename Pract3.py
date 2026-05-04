def show(arr, current_pos, min_pos):
    result = ""
    for i in range(len(arr)):
        if i == current_pos:
            result += f"<{arr[i]}> "   # current boundary position
        elif i == min_pos:
            result += f"{{{arr[i]}}} " # current minimum element
        else:
            result += f"{arr[i]} "
    print(result)
def selection_sort_with_steps(arr):
    n = len(arr)
    for i in range(n - 1):
        smallest = i
        print(f"\n{'---' * 10}")
        print(f"Pass {i + 1}")
        print(f"{'---' * 10}")
        print("Starting array: ", end="")
        show(arr, i, smallest)
        for j in range(i + 1, n):
            print(f"\nComparing {arr[j]} with current smallest {arr[smallest]}")
            if arr[j] < arr[smallest]:
                smallest = j
                print(f"  -> New smallest found: {arr[smallest]}")
            show(arr, i, smallest)
        if smallest != i:
            print(f"\nSwapping {arr[i]} and {arr[smallest]}")
            arr[i], arr[smallest] = arr[smallest], arr[i]
        else:
            print("\nNo swap needed in this pass")
        print(f"Array after pass {i + 1}: ", end="")
        show(arr, -1, -1)
# ---- Main ----
if __name__ == "__main__":
    n = int(input("Enter number of elements: "))
    arr = []
    for i in range(n):
        val = int(input(f"Enter value {i + 1}: "))
        arr.append(val)

    print("\nOriginal Array: ", end="")
    show(arr, -1, -1)
    selection_sort_with_steps(arr)
    print("\nFinal Sorted Array: ", end="")
    show(arr, -1, -1)
