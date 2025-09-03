

l = []

count = 0
a = 0
b = 0
d = 0
name = ''
f = []
g = 0
l2 = []

while True:
    a = input('Please enter a name.')
    if a == 'Stop':
        break
    b = int(input('Please enter how many marks he got.'))
    c = (a, b)
    l.append(c)

print(l)

for i in l:
    if i[1] > g:
        g = i[1]
        name = i[0]

print('The student who got the highest number of marks was {} with a score of {}'.format(name, g))
    

