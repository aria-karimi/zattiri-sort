from zattiriSort import zattiriSort

inputStr = input("Enter numbers to sort, separated by spaces: ")
try:
    inputArray = list(map(int, inputStr.split()))
    sortedArray = zattiriSort(inputArray)
    print("Sorted array:", sortedArray)
except ValueError:
    print("Please enter valid integers separated by spaces.")