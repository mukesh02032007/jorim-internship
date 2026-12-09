#List
nums = [5, 1, 9, 3]
nums.append(7)         # add at end
nums.sort()            # [1, 3, 5, 7, 9]
print(nums[0], nums[-1])   # first, last
print(nums[1:3])           # slicing: [3, 5]
print(nums[::-1])          # reversed

#Tuple
point = (10, 20)
x, y = point           # unpacking use it for dont change

#Set
tags = {"a", "b", "a"}     # {'a', 'b'}
print({1, 2, 3} & {2, 3, 4})   # common: {2, 3}

#Dict
student = {"name": "Mukesh", "marks": 85}
student["age"] = 21
print(student.get("name", "unknown"))   # safe lookup
for k, v in student.items():
    print(k, v)

#Comprehensions
sq=[i*i for i in range(5)]
print(sq)
even=[i for i in range(10) if i%2==0]
print(even)
len={w:len(w) for w in ["hi","python"]}
print(len)

#useful extras
from collections import Counter
print(Counter("mississippi").most_common(2))   # [('i', 4), ('s', 4)]

