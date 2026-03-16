# # Missing Number
# Write a function to find the missing number in a given integer array of 1 to 100. The function takes to parameter the array and the number of elements that needs to be in array.  For example if we want to find missing number from 1 to 6 the second parameter will be 6.

# Example

# missing_number([1, 2, 3, 4, 6], 6) # 5

# first solution:

#  okay, sum from 1 to 6 without 5 -> 16 
#  sum from 1 to 6 with 6 is -> 21
#  sum from 1 to 6 with missing number  -  sum from 1 to 6 without 5 =  the missing number



def missing_number(arr,n):
    # sum from 1 to len(arr) including missing number
    sum = 0
    for i in range(1,len(arr)+2):
        sum+=i
    # sum excluding missing number
    sumExclude = 0
    for i in arr:
        sumExclude+=i
    

    return sum - sumExclude

# Okay solution first solution works :) 

print(missing_number([1,2,3,4,6],8))


# second solution 

# iterate and num +1 isn't equal to the next element, then the next element is num +1,return and terminate the function

def missing_Number(arr,n):

    arr = sorted(arr)
    for i in range(len(arr)):
        if arr[i]+1 != arr[i+1]:
            return arr[i]+1

# second solution works :) 


print(missing_Number([1,2,5,4,6],6))




# 3rd solution most optimized

# sum from 1 to n  is  n(n + 1)  / 2    all divided by 2 

# s0..: 

def missingg_num(arr,n):
    # sum including from 1 to n 
    # O(1) time
    total = n*(n+1) // 2      
    # sum excluding missing number      O(n) time
    actual = sum(arr)    

    return total - actual

print(missingg_num([1,2,3,4,6],6))
# O(n) solution











