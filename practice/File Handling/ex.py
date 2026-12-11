'''
Create marks.csv with columns name,mark. Include 2 bad rows (a blank mark, and the text "absent").
Read it and print every name and mark.
Skip bad rows with try/except ValueError and count how many you skipped.
Print the average, highest and lowest mark.
Write the results to report.json.'''
import csv ,json
marks=[]
skipped=0
with open("marks.csv","r") as f:
    r=csv.reader(f)
    next(r)
    for i in r:
        try:
            score=int(i[1])
            marks.append(score)
        except ValueError:
            skipped+=1
            continue
print(f"Valid marks: {marks}")
print(f"Skipped rows: {skipped}")
print("avg=",sum(marks)/len(marks))
print("highest mark=",max(marks))
print("lowest mark=",min(marks))
with open("reports.json","w") as f:
    json.dump({"avg":sum(marks)/len(marks),"max":max(marks),"min":min(marks)},f,indent=2)

#Handle a missing file: show "marks.csv not found" instead of a crash.
try:
    with open("mark.csv") as f:
        print(f.read())
except FileNotFoundError:
    print("marks.csv not found")