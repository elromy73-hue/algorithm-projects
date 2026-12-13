def insertion_sort(arr, low, high):
    for i in range(low + 1, high):
        key = arr[i]
        j = i - 1
        while j >= low and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def merge(arr, low, mid, high):
    left = arr[low:mid]
    right = arr[mid:high]
    i = j = 0
    k = low
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1
    arr[k:high] = left[i:] + right[j:]


def _sort(arr, low, high, cutoff):
    if high - low <= max(cutoff, 1):
        insertion_sort(arr, low, high)
        return
    mid = (low + high) // 2
    _sort(arr, low, mid, cutoff)
    _sort(arr, mid, high, cutoff)
    merge(arr, low, mid, high)


def hybrid_sort(data, cutoff=32):
    arr = list(data)
    _sort(arr, 0, len(arr), cutoff)
    return arr
