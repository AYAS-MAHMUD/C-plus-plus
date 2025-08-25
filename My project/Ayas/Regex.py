# there are number of functions depending ways of working
'''1.Search() 2. match() 3.finditer() 4.findall() 5.split() and more'''

'''1 Search'''
# import re   # re is a module
# pattern = r'PYTHOn'  #pattern to search  #r' is a row string
# data = "python is a very high level programming language"
# m=re.search(pattern,data,re.IGNORECASE)# re.IGNORECASE ->UPPER case or lower case allow..re.ignorecase is a flags
# print(m)       
# if m:
#     print("pattern is found",m.group()) # m.group() ->pattern is found (python)
# else:
#     print("pattern is not found")

'''2 Match'''
# import re 
# pattern = 'PYTHOn'  #pattern to search
# data = "python is a very high level programming language"
# m=re.match(pattern,data,re.IGNORECASE) # match -> search for a pattern at the beginning of a string
# print(m) 

'''3 Compile'''
#regular expression object :- re.compile(pattern,flags)
# import re 
# pattern = re.compile(r'pytHon',re.IGNORECASE) 
# data = "python is a very high level programming language"
# m=re.match(pattern,data) 
# print(m) 
# print(type(m))
# if m:
#     print("found: ",m.group())
# else:
#     print("not found")

'''4 finditer'''# Error
# import re
# pattern =re.compile('ab',re.IGNORECASE)
# data = 'abaababa'
# match_iter=re.finditer(pattern,data)

# for match in match_iter:
#     print(match)
# '''
# total accurences:-3
# first:-0
# second:-3
# third:-5
# '''

'''5 findall'''
# import re
# pattern='bb'
# data='bbbababab'
# a=re.findall(pattern,data)
# print(a)

# import re
# pattern = r'[0-9]'
# data ='the price is $100.'
# match_iter=re.findall(pattern,data)
# print(match_iter)

'''6.. find digit in given data'''
# import re
# pattern = r'[^a-zA-Z]' # [0-9],[a-z],[A-Z]
# data ='the priCe is $100.'
# match_iter=re.findall(pattern,data)
# print(match_iter)
'''
# '\d':-matches any digit character
# '\D':-matches any non digit character
# '\w':-matches any word character (alphanumeric plus underscore)
# '\W':-matches any non word character
# '\s':-matches any whitespace character(spaces,tabs,newlines,etc)
# '\S':-matches any non whitespace character (without spaces,tabs,newlines,etc)
# '\b':-matches a word boundary
# '\A':-startswith
# '\Z':-endswith '''

import re
pattern = r'A'
data= 'hello, my phone  (number) _ is % 124'
result = re.findall(pattern,data)

# for match in result: # if finditer 
#     print(match.start(),match.group())
print(result)
