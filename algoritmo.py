def bubble_sort(array):
    n = len(array)
    for i in range(n):
        sorted = True

        for x in range(n - i - 1):
            if array[x] > array[x + 1]:
                array[x], array[x + 1] = array[x + 1], array[x]
                sorted = False
        if sorted:
            break

    return array
