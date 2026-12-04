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

print('---- Part 2 -----')

def check_square_uniqueness(squares, new_square):
    if len(squares) == 0:
        return True
    for square in squares:
        match_count = 0
        for coordinate in square:
            if coordinate in new_square:
                match_count += 1
        if match_count == 4:
            return False
    return True

# Test square uniqueness
test_squares = [
    [
        # one exact the same
        [[0, 0], [1, 0], [1, 1], [0, 1]]
    ], 
    [
        # one but shuffled
        [[1, 1],[1, 0], [0, 1], [0, 0]]
    ], 
    [
        # two where only one fits
        [[2, 2], [2, 2], [2, 2], [2, 2]], 
        [[0, 0], [1, 0], [1, 1], [0, 1]], 
    ], 
    [
        # close but one coordinate is off
        [[0, 0], [1, 0], [1, 1], [0, 2]]
    ], 
    [
        # squares is empty
    ], 
]
new_square = [[0, 0], [1, 0], [1, 1], [0, 1]]
results = [False, False, False, True, True]

for index, squares in enumerate(test_squares):
    result = check_square_uniqueness(squares, new_square)
    if result != results[index]:
        print(f'Test Fail: expected {results[index]} got {result}')

result = check_square_uniqueness([], new_square)
if not result: 
    print(f'Test Fail: not true for empty squares')


def count_squares_rotated(rows):
    print_debug = False
    # Idea: Remember the "path" to the next tree, then rotate that three times by 90 degrees to walk a square. If a tree is at the end of each path, we have a square.
    squares = []

    # calculate trees
    tree_coordinates = []
    for row_index, row in enumerate(rows): 
        for column_index, ground in enumerate(row):
            if ground == '#':
                tree_coordinates.append([row_index, column_index])

    if print_debug:
        print()
        print(f'found {len(tree_coordinates)} trees')
        print(f'tree_coordinates: {tree_coordinates}')

    for tree_index, tree in enumerate(tree_coordinates):
        if print_debug:
            print("---")
        paths = []
        loop_index = tree_index + 1
        while loop_index < len(tree_coordinates) - 1:
            loop_index += 1
            path = [tree_coordinates[loop_index][0] - tree[0], tree_coordinates[loop_index][1] - tree[1]]
            paths.append(path)

        if print_debug:
            print(f'for tree at {tree}:')
            print(f'found {len(paths)} paths')
            print(f'paths: {paths}')

        for path in paths:
            top = tree
            right = [tree[0] + path[0], tree[1] + path[1]]
            bottom = [right[0] + path[1], right[1] - path[0]]
            left = [bottom[0] - path[0], bottom[1] - path[1]]
            circle = [left[0] - path[1], left[1] + path[0]]

            if print_debug:
                print(f'circle check: {top == circle}')

            square = [top, right, bottom, left]

            if print_debug:
                print(f'evaluating square: {square}')
                print(f'square list: {squares}')
                
            if bottom not in tree_coordinates:
                continue

            if left not in tree_coordinates:
                continue


            if check_square_uniqueness(squares, square):
                squares.append(square)
                if print_debug:
                    print(f'evaluation success')
                    print(f'square list: {squares}')

    return len(squares)

example_files = [
    #'../input/day_03_examples/diagonal/01.csv',
    '../input/day_03_examples/diagonal/02.csv',
    #'../input/day_03_examples/diagonal/03.csv',
    #'../input/day_03_examples/diagonal/04.csv',
    #'../input/day_03_examples/diagonal/05.csv',
    #'../input/day_03_examples/diagonal/06.csv',
    #'../input/day_03_examples/diagonal/07.csv',
    #'../input/day_03_examples/diagonal/08.csv',
]

example_solutions = [
    #1, 
     1, 
    # 1, 1, 6, 6, 5, 196
]

print("TESTING")

all_succeeded = True
failures = ''

for index, path in enumerate(example_files):
    rows = read_file(path)
    solution = count_squares_rotated(rows)
    if not solution == example_solutions[index]:
        all_succeeded = False
        failures = failures + f'expected {example_solutions[index]}, result {solution} for rows : {rows} of path {path} /n'

print("TEST RESULTS")
print(failures)
print(f'all succeeded: {all_succeeded}')

print("LETS JUST TRY")

rows = read_file(file_path)
solution = count_squares_rotated(rows)
print(f'SOLUTION: {solution}')