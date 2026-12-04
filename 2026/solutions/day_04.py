import csv

def count_distinct(barcode):
    colors = []
    count = 0
    has_unknown = False
    for char in barcode:
        if char == '?':
            has_unknown = True
        else:
            if char not in colors:
                colors.append(char)
                count += 1
    if has_unknown:
        colors.append('?')
        if count == 0:
            count = 1
    return count, colors


# Test count distinct
test_input = ['???', 'a?a?a?a', 'ababa?aba']
test_counts = [1, 1, 2]
test_colors = [['?'], ['a', '?'], ['a', 'b', '?'] ]
for index, barcode in enumerate(test_input):
    count, colors = count_distinct(barcode)
    if count != test_counts[index] or colors != test_colors[index]:
        print(f'FAIL: test case: count_distinct, expected: count {test_counts[index]} got {count}; colors {test_colors[index]} got {colors}')
# ----


def fits_code(bar_char, window_char): # UNTESTED
    fits = False
    overwrite = False
    if bar_char == window_char:
        fits = True
    if bar_char == '?' or window_char == '?':
        fits = True
        if bar_char != '?':
            overwrite = True
    return fits, overwrite
    

def barcode_cost(barcode):
    print_stuff = False
    # if barcode == 'o??v???y':
    #     print_stuff = True
    if print_stuff:
        print()
        print(f'evaluating barcode: {barcode}')
    bar_length = len(barcode)
    count, colors = count_distinct(barcode)
    # return early for cost 1 barcodes
    if count == 1:
        return 1
    # return early for all distinct barcodes
    if count == bar_length: # UNTESTEED -> May be a risk
        return count
    # Idea: Use a "Window" to go across the barcode, growing window only when necessary. Length of window equals cost
    instruction_code = [barcode[0]]
    instruction_index = 0
    instruction_start = 0
    # IMPORTANT FIX: let a barcode overwrite a window '?'
    code_index = 0
    while code_index < len(barcode):
        char = barcode[code_index]
        if print_stuff:
            print()
            print(f'comparing: {char}, {instruction_code[instruction_index]}')
            print(f'checking char: {char} at index {code_index}')
            print(f'instruction code: {instruction_code} at index {instruction_index} with sum {instruction_start + instruction_index} from start {instruction_start}')
        # check if this char fits !
        fits, overwrite = fits_code(char, instruction_code[instruction_index])
        if fits:
            # handle overwrite first BEFORE moving on
            if overwrite:
                instruction_code[instruction_index] = char                

            # move on to next one for the next loop
            code_index += 1
            if instruction_index == len(instruction_code) -1:
                # loop the instruction index if it would go out of bounds
                instruction_index = 0
                instruction_start = code_index
                if print_stuff:
                    print(f'branch: fit, reloop')
            else:
                instruction_index += 1
                if print_stuff:
                    print(f'branch: fit, no loop')
                
        else:
            # it did not fit, restart with a longer instruction
            if print_stuff:
                print(f'branch: no fit, restart')
            
            instruction_length = len(instruction_code)
            instruction_code = []
            instruction_index = 0
            instruction_start = 0
            code_index = 0

            backtrack_index = 0
            while backtrack_index <= instruction_length:
                instruction_code.append(barcode[backtrack_index])
                backtrack_index += 1

    return len(instruction_code)


# Test barcode cost

# Early return for singles
test_input = ['???', 'a?a?a?a', 'ababa?aba']
test_one = [True, True, False]
for index, barcode in enumerate(test_input):
    cost = barcode_cost(barcode)
    is_one = cost == 1
    if is_one != test_one[index]:
        print(f'FAIL: test case: barcode_cost_one, expected: cost to be one {test_one[index]} got {is_one}')

# Text examples
example_input = ['rgbrgbrgbr', '?rv', 'o??v???y', '??bg?v??', '??b?????', '???', 'rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r']
example_results = [3, 2, 5, 4, 1, 1, 16]
for index, barcode in enumerate(example_input):
    cost = barcode_cost(barcode)
    if cost != example_results[index]:
        print(f'FAIL: test case: barcode_cost_examples, expected: cost to be {example_results[index]} got {cost} for bacrode {barcode}')


# run the thing

def read_file (path):
    rows = list()
    with open (path, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            rows.append(row)

    return rows

rows = read_file('../input/day_04.csv')

cost_sum = 0
full_code = ''

for row in rows:
    cost = barcode_cost(row)
    cost_sum += cost
    full_code += row[0]

print(f'Part 1: {cost_sum}')

# PART 2 - Run the very long thing

full_cost = barcode_cost(full_code)

print(f'Part 2: {full_cost}')