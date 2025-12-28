def partition(input_array, Low, High):
	pivot = input_array[High]
	index = Low - 1
	for SecondIndex in range(Low, High):
		if input_array[SecondIndex] < pivot:
			index += 1
			input_array[index], input_array[SecondIndex] = input_array[SecondIndex], input_array[index]
	input_array[index + 1], input_array[High] = input_array[High], input_array[index + 1]
	return (index + 1)
	

def quicksort(input_array, Low, High):
	if Low < High:
		partitioning_index = partition(input_array, Low, High)
	
		quicksort(input_array, Low, partitioning_index - 1)
		quicksort(input_array, partitioning_index + 1, High)

if __name__ == "__main__":
	input_array = [2, 10, 3, 23, 1, 45, 24, 100]
	quicksort(input_array, 0, len(input_array)-1)
	print(input_array) # [1, 2, 3, 10, 23, 24, 45, 100]
