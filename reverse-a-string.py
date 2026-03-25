sentence=input("enter a string")
string=""

for i in sentence:
    string=i+string

print("\n the original is",sentence)
print("\n the reverse is",string)