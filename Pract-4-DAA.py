def max_sum_(subarray):
  constraint = 5
  mid=len(resources)//2
  first_half_resources = resources[:mid]
  print(first_half_resources)
  second_half_resources = resources[mid:]
  print(second_half_resources)


  sum_first_half = sum(first_half_resources)
  sum_second_half = sum(second_half_resources)


  return max(sum_first_half, sum_second_half)


resources = [2,1,3,4]
result = max_sum_(resources)
print(result)


def cross_sum(subaray):
    left_sum = float('-inf')
    total = 0
    for i in range(mid, left - 1, -1):
        total += arr[i]
        if total > left_sum:
            left_sum = total


    right_sum = float('-inf')
    total = 0
    for i in range(mid + 1, right + 1):
        total += arr[i]
        if total > right_sum:
            right_sum = total


    return left_sum + right_sum


def max_subarray_sum(arr, left, right):


    if left == right:
        return arr[left]


    mid = (left + right)//2


    left_sum = max_subarray_sum(arr, left, mid)


    right_sum = max_subarray_sum(arr, mid + 1, right)


    cross_sum = max_crossing_sum(arr, left, mid, right)


    return max(left_sum, right_sum, cross_sum)
