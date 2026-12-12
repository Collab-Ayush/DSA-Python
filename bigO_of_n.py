# We check every book one by one as we don't know it's location so it takes forever...

def get_elements(arr):
    for elements in arr:
        print(elements)

numbers = [10,20,30,40,50]

print(get_elements(numbers))

# The loop visits every element once.

# If there are n elements, the loop runs n times.

# Time Complexity: O(n)