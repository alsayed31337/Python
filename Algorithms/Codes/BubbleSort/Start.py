def BubbleSortN(List):
	ListLength = len(List)
	Index = 0
	while ListLength > 1:
		for Index in range(1, ListLength):
			if List[Index - 1] > List[Index]:
				List[Index - 1], List[Index] = List[Index], List[Index - 1]
		ListLength = Index
	return List


def BubbleSortP(List):
	ListLength = len(List)
	Index = 0
	while ListLength > 1:
		for Index in range(0, ListLength - 1):
			if List[Index] > List[Index + 1] :
				List[Index + 1], List[Index] = List[Index], List[Index + 1]
		ListLength = Index
	return List


if __name__ == "__main__":
	StringNumbers = input("Numbers:")
	ListNumbers = list(StringNumbers)
	print("BubbleSortN: " + ", ".join(BubbleSortN(ListNumbers)))
	print(ListNumbers)
	print("BubbleSortP: " + ", ".join(BubbleSortP(ListNumbers)))