import csv

input_file = '../input/day_01.csv'

input_numbers = []
individual_counts = dict()

with open(input_file, newline='', encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        input_numbers.append(row[0])

for individual_number in input_numbers:
    if individual_number in individual_counts:
        prevCount = individual_counts[individual_number]
        newCount = prevCount + 1
        individual_counts[individual_number] = newCount
    else:
        individual_counts[individual_number] = 1

# sanity check
counts = list(individual_counts.values())
counts.sort()

for value in counts:
    print(str(value))

# calculate highest
h1 = tuple([-1, -1])
h2 = tuple([-1, -1])
h3 = tuple([-1, -1])

for counted_number in list(individual_counts):
    # print('key: ' + str(counted_number) + " ; value: " + str(individual_counts[counted_number]))
    
    num_count = individual_counts[counted_number]
    if num_count > 5:
        print('key: ' + str(counted_number) + " ; value: " + str(individual_counts[counted_number]))
    
    # check if higher than first
    if (h1[1] < num_count):
        # move old h1 down!
        if h2[1] < h1[1]:
            # move old h2 down!
            if h3[1] < h2[1]:
                h3 = h2
            h2 = h1
        else:
            # check h3 for h1 too!
            if h3[1] < h1[1]:
                h3 = h1            
        h1 = [counted_number, num_count]
        continue

    # check if higher than second
    if (h2[1] < num_count):
         # move old h2 down!
        if h3[1] < h2[1]:
            h3 = h2
        h2 = [counted_number, num_count]
        continue

    # check if higher than third
    if (h3[1] < num_count):
        h3 = [counted_number, num_count]
        continue

print(h1)
print(h2)
print(h3)

calculate_code = int(h1[0]) * int(h2[0]) * int(h3[0])
print("code based calculation solution: " + str(calculate_code))

calculate_raw = 273 * 812 * 297
print("hardcoded calculation solution: " + str(calculate_raw))

sanity_calc = 76 * 57 * 43
print("sanity calc is: " + str(sanity_calc))

print("solutions are the same" + str(calculate_raw == calculate_code))

print ("Part 2 : low bound")

# calculate lowest
l1 = tuple([1000000, 1000000])
l2 = tuple([1000000, 1000000])
l3 = tuple([1000000, 1000000])

for counted_number in list(individual_counts):
    # print('key: ' + str(counted_number) + " ; value: " + str(individual_counts[counted_number]))
    
    num_count = individual_counts[counted_number]
    if num_count < 3:
        print('key: ' + str(counted_number) + " ; value: " + str(individual_counts[counted_number]))
    
    # check if lower than first
    if (l1[1] > num_count):
        # move old l1 down!
        if l2[1] > l1[1]:
            # move old l2 down!
            if l3[1] > l2[1]:
                l3 = l2
            l2 = l1
        else:
            # check l3 for l1 too!
            if l3[1] > l1[1]:
                l3 = l1            
        l1 = [counted_number, num_count]
        continue

    # check if lower than second
    if (l2[1] > num_count):
         # move old l2 down!
        if l3[1] > l2[1]:
            l3 = l2
        l2 = [counted_number, num_count]
        continue

    # check if lower than third
    if (l3[1] > num_count):
        l3 = [counted_number, num_count]
        continue



print(l1)
print(l2)
print(l3)

calculate_code = int(l1[0]) * int(l2[0]) * int(l3[0])
print("code based calculation solution: " + str(calculate_code))

calculate_raw = 591 * 128 * 658
print("hardcoded calculation solution: " + str(calculate_raw))

print("solutions are the same" + str(calculate_raw == calculate_code))