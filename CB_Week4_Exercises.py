#!/usr/bin/env python
# coding: utf-8

# In[1]:


# 8.2
# Read documentation for string method called 'count'
help(str.count)


# In[2]:


# Write invocation that counts the number of a's in 'banana'
'banana'.count('a')


# In[6]:


# 8.3 
# A string slice can have a third index that specifies step size
# s[start:end:step size]
# if start and end are not defined, program assumes first and last index
# but if start and end are not defined AND step size is negative, program assumes last and first index
# is_palindrome starts with first and last letter, comparest them to eachother.
# If they're equal, then it moves one letter in from each end, and compares those letters

def is_palindrome(s):
    i = 0             # first character
    j = len(s) - 1    # since python indexing starts at 0, last letter is at length - 1 position

    while i < j:
        if s[i] != s[j]:
            return False
        i += 1        # advance i to the right by 1
        j -= 1        # move j to the left by 1

    return True 


# In[7]:


# test 'banana'
is_palindrome('banana')


# In[8]:


# Write a one-line version of is_palindrome
# Instead of checking letter by letter, we can compare the entire string to the inverse of the entire string.
# If both match, it's a palindrome (True)
# If they do not match each other, it's not a palindrom (False)

def is_palindrome(s): return s == s[::-1]


# In[9]:


# testing
is_palindrome('banana')


# In[11]:


# more testing
is_palindrome('hannah')
is_palindrome('racecar')
is_palindrome('tacocat')

