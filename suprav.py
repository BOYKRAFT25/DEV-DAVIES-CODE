
nums = []

for i in range(3):
    value = int(input(f"Enter integer {i+1}: "))
    nums.append(value)


total_sum = 0
smallest = nums[0]
largest = nums[0]


for num in nums:
    total_sum += num
    
    if num < smallest:
        smallest = num
        
    if num > largest:
        largest = num

average = total_sum / len(nums)
product = smallest * largest


print("\nResults:")
print("Numbers:", nums)
print("Sum:", total_sum)
print("Average:", average)
print("Smallest:", smallest)
print("Largest:", largest)
print("Product of smallest and largest:", product)