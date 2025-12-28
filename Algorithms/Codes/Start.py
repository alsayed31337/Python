from BubbleSort.Start import BubbleSortN
import Common
import BubbleSort

someList = Common.randomIntInList()
BubbleSort.BubbleSortN(someList)
Common.unsortedListPrint(someList)
Common.sortedListPrint("Bubble", 2, someList)