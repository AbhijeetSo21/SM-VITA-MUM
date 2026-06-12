dict = {'A' : [1, 2, 3, 4], 'B' : [5, 6, 7, 9, 20, 66], 'C' : [8, 9, 10, 11]}
# print(len(dict['A']))
# print(len(dict))

for i in [key for key in dict.keys()]:
    print(len(dict[i]), end = '  ')
