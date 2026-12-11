with open("marks.csv",encoding="utf-8") as f:
    t=f.read()
print(t)

import csv
with open("marks.csv",newline="",encoding="utf-8") as f:
    r=list(csv.DictReader(f))
print(r)

import json
with open("report.json","w",encoding="utf-8") as f:
    json.dump({"avg":80},f,indent=2)   #create json and write

try:
    n=int("abc")
except ValueError:
    print("not a number")
except FileNotFoundError:
    print("no file found")