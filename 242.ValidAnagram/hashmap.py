# ==========================================================================

# Time complexity: O(n)
# Space complexity: O(1)

# Store number of occurrences of each letter in hash map
# Space will always be within the range of possible characters in a word

# ==========================================================================

def isAnagram(s: str, t: str) -> bool:

    # If strings aren't the same length, they can't be anagrams
    if (len(s) != len(t)):
        return False

    hashmap_s = {}                   # Hashmap to count number of times each letter has been seen
    for letter in s:
        if letter not in hashmap_s:  # If the letter hasn't been added to hashmap, do so
            hashmap_s[letter] = 0
        else:
            hashmap_s[letter] += 1   # Otherwise, increment number of times seen by 1
    
    hashmap_t = {}                   # Repeat process for other word (t)
    for letter in t:
        if letter not in hashmap_t:
            hashmap_t[letter] = 0
        else:
            hashmap_t[letter] += 1
    
    if hashmap_s == hashmap_t:  # If the hashmaps have the same number of letter occurrences, they're anagrams
        return True
    
    return False


# ==========================================================================

s = "anagram"
t = "nagaram"

print(isAnagram(s, t))

# ==========================================================================
