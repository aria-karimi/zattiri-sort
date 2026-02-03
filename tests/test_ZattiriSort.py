from zattiriSort import zattiriSort
from random import randint

MAXELEMENTS = 5
MAXINDIVIDUALVALUE = 1000
TESTPERCASE = 10

def testZattiriSort():
    for numElements in range(1, MAXELEMENTS + 1):
        for _ in range(TESTPERCASE):
            testArray = [randint(0, MAXINDIVIDUALVALUE) for _ in range(numElements)]
            sortedArray = sorted(testArray)
            assert zattiriSort(testArray) == sortedArray, f"Failed for input: {testArray}"

    print(f"All tests passed for arrays with up to {MAXELEMENTS} elements.")