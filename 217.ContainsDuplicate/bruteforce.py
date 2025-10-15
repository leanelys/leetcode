# ==========================================================================

# Time complexity: O(n^2)
# Space complexity: O(1)

# Works for small datasets, but times out for big ones

# ==========================================================================

def containsDuplicate(nums: list[int]) -> bool:
    for i in range(len(nums)):
        for j in range(len(nums)):
            if i == j:
                continue
            elif nums[i] == nums[j]:
                return True
    return False

# ==========================================================================

test1 = [1, 2, 3, 1]
test2 = [1, 2, 3, 4]

print(containsDuplicate(test1)) # true
print(containsDuplicate(test2)) # false

# ==========================================================================
