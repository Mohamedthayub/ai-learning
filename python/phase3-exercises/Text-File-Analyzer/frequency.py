items = ['apple', 'banana', 'apple', 'orange', 'banana', 'banana']

freq = {}

for item  in items:
    freq[item] =  freq.get(item,0) + 1
largest = 0;
for key,value in freq.items():
    if(value > largest):
        word = key
        largest = value


print(word)
print(largest)