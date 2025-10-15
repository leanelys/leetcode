# ==========================================================================

# Time complexity: O(n)
# Space complexity: O(n)

# Store values in dictionary
# key = number, value = amount of times it's appeared
# check if any numbers were seen more than once
# We don't need to know exactly how many of each element we found though,
# so it's not the most straightforward solution

# ==========================================================================

def containsDuplicate(nums: list[int]) -> bool:
    hashmap = dict()

    for num in nums:
        hashmap[num] = hashmap.get(num, 0) + 1
        
    for key in hashmap:
        if hashmap[key] >= 2:
            return True
    
    return False


# ==========================================================================

test1 = [1, 2, 3, 1]
test2 = [1, 2, 3, 4]

print(containsDuplicate(test1)) # true
print(containsDuplicate(test2)) # false

# ==========================================================================
