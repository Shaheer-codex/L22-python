import array as arr

array_num = arr.array('i', [1, 2, 3, 4, 5])
print("Original array:"+ str(array_num))

array_num.reverse()
print("Reversed array:"+ str(array_num))