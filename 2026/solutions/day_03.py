import csv

# Tested
def read_file (path):
    rows = list()
    with open (path, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            rows.append(row[0])

    return rows


# Tested
def is_tree(char):
    if char == '#':
        return True
    if char == '.':
        return False
    print('is tree failed')



def find_squares (rows):
    #print(f'finding squares for: {rows}')
    square_count = 0
    for column_index, row in enumerate(rows):
        #print(row)
        # skip the last row
        if column_index >= len(rows) -1:
            #print(f'broke with row lenght {len(rows)}')
            break
        for row_index, char in enumerate(row):
            # print all coordinates for testing
            #print(f'{char} at coordinates row: {row_index}, column: {column_index} of complete row {row}')
            # skip only the last => can't be the top left
            if row_index == len(row) -1:
                #print('skipped as last of row')
                continue
            # check if it is a tree and set as top left
            if is_tree(char):
                #print(f'[{column_index}, {row_index}] is tree')
                right_candidates = []
                for right_index, char_right in enumerate(row):
                    if right_index <= row_index:
                        continue
                    if is_tree(char_right):
                        right_candidates.append(right_index)
                #print(f'[{column_index}, {row_index}] has right: {right_candidates}')
                down_candidates = []
                for down_index, row_down in enumerate(rows):
                    if down_index <= column_index:
                        continue
                    char_down = row_down[row_index]
                    if is_tree(char_down):
                        down_candidates.append(down_index)
                #print(f'[{column_index}, {row_index}] has down: {down_candidates}')            
                for right_candidate in right_candidates:
                    for down_candidate in down_candidates:
                        # candidates must be equidistant from first !!
                        dist_right = right_candidate - row_index
                        dist_down = down_candidate - column_index
                        if dist_right != dist_down:
                            #print('candidates are not equidistant')
                            continue
                        #print(f'candidate [{down_candidate}, {right_candidate}] is {rows[down_candidate][right_candidate]}')
                        if is_tree(rows[down_candidate][right_candidate]):
                            square_count = square_count + 1
    return square_count



paths_with_one = [
    '../input/day_03_examples/one_square/01.csv',
    '../input/day_03_examples/one_square/02.csv',
    '../input/day_03_examples/one_square/03.csv',
    '../input/day_03_examples/one_square/04.csv'
]

paths_with_two = [
    '../input/day_03_examples/two_square/01.csv',
    '../input/day_03_examples/two_square/02.csv',
    '../input/day_03_examples/two_square/03.csv',
    '../input/day_03_examples/two_square/04.csv'
]

path_five_square = '../input/day_03_examples/five_square/01.csv'
path_thirty_square = '../input/day_03_examples/thirty_square/01.csv'

file_path = '../input/day_03.csv'

print("TESTING")

all_succeeded = True
failures = ''

for path in paths_with_one:
    rows = read_file(path)
    solution = find_squares(rows)
    if not solution == 1:
        all_succeeded = False
        failures = failures + f'expected 1, result {solution} for rows : {rows} of path {path} /n'

for path in paths_with_two:
    rows = read_file(path)
    solution = find_squares(rows)
    if not solution == 2:
        all_succeeded = False
        failures = failures + f'expected 2, result {solution} for rows : {rows} of path {path} /n'

rows = read_file(path_five_square)
solution = find_squares(rows)
if not solution == 5:
    all_succeeded = False
    failures = failures + f'expected 5, result {solution} for rows : {rows} of path {path} /n'


rows = read_file(path_thirty_square)
solution = find_squares(rows)
if not solution == 30:
    all_succeeded = False
    failures = failures + f'expected 30, result {solution} for rows : {rows} of path {path} /n'


print("TEST RESULTS")
print(failures)
print(f'all succeeded: {all_succeeded}')

print("SOLUTION")

rows = read_file(file_path)
solution = find_squares(rows)
print(f'SOLUTION: {solution}')


