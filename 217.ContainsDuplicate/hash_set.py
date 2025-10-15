# ==========================================================================

# Time complexity: O(n)
# Space complexity: O(n)

# two ways to use a set:
    # return if the length of the og list is the same as the length of
    # the list as a set. 
    # if there's no duplicates, they'll be the same length

    # create a set and iterate through the list, adding every value to the
    # set but checking if it already exists before adding
    # if it already exists in the set, that's a duplicate

# solution 1 ran for 18ms
# solution 2 ran for 12ms
# same space used for both

# ==========================================================================

def containsDuplicate(nums: list[int]) -> bool:
    # return len(nums) != len(set(nums))

    seen = set()
    for num in nums:
        if num in seen: # duplicate
            return True
        seen.add(num)
    return False


# ==========================================================================

test1 = [1, 2, 3, 1]
test2 = [1, 2, 3, 4]

print(containsDuplicate(test1)) # true
print(containsDuplicate(test2)) # false

# ==========================================================================
