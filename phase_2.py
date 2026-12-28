import numpy as np
                        # SLicing of 2d Array 

# array_2d =  np.array([[1,2,3],
#                       [4,5,6],
#                       [7,8,9]])

# print("Entire row slicing ", array_2d[1])
# print("more specific", array_2d[1][2])
# print("Entire column", array_2d[:,1])

                    # Sorting 
                    
# unsort_arr = np.array([1,2,6,4,8,3,9])
# print(np.sort(unsort_arr))


                    # 2d-array sorting axis0 = row axis1 = column  
# unsort2 = np.array([[8,7], [6,5], [4,3]])
# print(np.sort(unsort2,axis=0))

                    # Filter
numbers  = np.array([1,2,3,4,5,6,7,8,9,10])
# filtered  = numbers[numbers % 2 == 0]
# print(filtered)

                    # Filtered by Mask 
mask  = numbers > 6
# print(numbers[mask])


                    # Fancy Indexing vs np.where()
indices = [0,2,4]
# print(numbers[indices])

where_resullt = np.where(numbers > 5 )
# print(where_resullt)

conditional_arr = np.where(numbers > 5, numbers * 4, numbers)
# print(conditional_arr)


                    # Adding or removing data 
# arr1 = np.array([1,2,3])
# arr2 = np.array([4,5,6])

# compbined = np.concatenate((arr1, arr2))
# print(compbined)


# for z in range(9):
#     print(z)



arra = np.array([1,2,3,4,5])
deleted = np.delete(arra, 2)
print("It only returns the whoe array only without that element",deleted)