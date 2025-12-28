def BucketSort(Array):
	pass

def InsertionSort(InputArray):
	for i in range(1, len(InputArray)):
		j = i
		while j > 0 and InputArray[j - 1] > InputArray[j]:
			InputArray[j], InputArray[j - 1] = InputArray[j - 1], InputArray[j]
			j = j - 1
	return InputArray

if __name__ == "__main__":
	Array = [2, 3, 1, 4, 5]
	BucketSort() 