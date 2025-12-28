def shellSort(InputArray): 
	ListLength = len(InputArray) 
	gap = ListLength//2
	while gap > 0: 
		for Index in range(gap, ListLength): 
			temp = InputArray[Index] 
			SecondIndex = Index
			while SecondIndex >= gap and InputArray[SecondIndex-gap] >temp: 
				InputArray[SecondIndex] = InputArray[SecondIndex-gap] 
				SecondIndex -= gap 
			InputArray[SecondIndex] = temp 
		gap //= 2
	return InputArray


InputArray = [ 12, 34, 54, 2, 3] 
print(f"Array before sorting: {InputArray}") 
print(f"Array after sorting: {shellSort(InputArray.copy())}")