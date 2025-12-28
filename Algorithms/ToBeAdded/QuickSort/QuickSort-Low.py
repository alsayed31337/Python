def Partition(Arr, Low, High):
	pivot = Arr[High]
	index = Low - 1
	for j in range(Low, High):
		if Arr[j] < pivot:
			index += 1
			Arr[index], Arr[j] = Arr[j], Arr[index]
	Arr[index+1], Arr[High] = Arr[High], Arr[index+1]
	#print(Arr)
	return index + 1
	

def QuickSort(Arr, Low, High):
	if Low < High:
		Pivot_Index = Partition(Arr, Low, High)	
		QuickSort(Arr, Low, Pivot_Index - 1)
		QuickSort(Arr, Pivot_Index + 1, High)

if __name__ == "__main__":
	#Arr = [2, 5, 1, 4, 3, 8]
	Arr = [3, 6, 2]
	QuickSort(Arr, 0, len(Arr) - 1)
	print(Arr)