#Word counter: given a sentence, print each word and how many times it appears (first with a plain dict, then with Counter).
words = input("Enter text: ").split()
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
for word, count in counts.items():
    print(word, ":", count)

from collections import Counter
a=input().split()
b=Counter(a)
for i,j in b.items():
    print(i,":",j)

#Remove duplicates, keep order: [3, 1, 3, 2, 1] should give [3, 1, 2]. Hint: a set plus a loop. Note that list(set(...)) loses the order.
num=[1,3,3,4,2,3,4]
s=set()
l=[]
for i in num:
    if i not in s:
        s.add(i)
        l.append(i)
print(l)

#Two lists to a dict: names = ["a","b"], marks = [90, 80] should give {"a": 90, "b": 80}. Hint: zip.
n=["nikhil","mukesh"]
m=[80,90]
s=dict(zip(n,m))
print(s)

#Top scorer: from a dict of name to marks, print the name with the highest marks.
scores = {"a": 90, "b": 80, "c": 95}
top_student = max(scores, key=scores.get)
print(top_student)  # c

#Comprehension drill: from range(1, 21), make a list of numbers divisible by 3, squared.
squares = [x**2 for x in range(1, 21) if x % 3 == 0]
print(squares)  # [9, 36, 81, 144, 225, 324]