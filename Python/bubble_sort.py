def Bubble_Sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr
arr=[40, 10, 30, 20, 50]
print("Original Array:", arr)
print("Sorted Array : ",Bubble_Sort(arr))