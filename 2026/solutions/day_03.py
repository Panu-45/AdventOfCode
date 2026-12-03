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


def count_squares_rotated(rows):
    # Idea: Remember the "path" to the next tree, then rotate that three times by 90 degrees to walk a square. If a tree is at the end of each path, we have a square.
        square_count = 0
        for column_index, row in enumerate(rows):
            if column_index >= len(rows) -1:
                break
            for row_index, char in enumerate(row):
                if row_index == len(row) -1:
                    continue
                # check if it is a tree and set as top
                if is_tree(char):
                    # We found a possible start point, every tree in the rectangle to the right or down is a candidate
                    top = [row_index, column_index]
                    print ('----')
                    print(f'top: {top}')
                    path_candidates = []
                    for down_index, row_down in enumerate(rows):
                        if down_index < column_index:
                            #print(f'continue triggered for {top} with d [? , {down_index}]')
                            continue
                        for right_index, char_right in enumerate(row_down):
                            if right_index < row_index:
                                #print(f'continue triggered for {top} with r,d [{right_index}, {down_index}]')
                                continue
                            if down_index == top[1] and right_index == top[0]:
                                # do not check the same as top
                                #print(f'equal triggered for {top} with r,d [{right_index}, {down_index}]')
                                continue
                            if is_tree(char_right):
                                path_candidates.append([right_index - row_index, down_index - column_index])

                    print(f'path candidates: {path_candidates}')

                    # filter candidates
                    to_be_removed = []
                    for candidate in path_candidates:
                        if candidate[0] == 0:
                            to_be_removed.append([candidate[1], candidate[0]])
                    print(f'to be removed {to_be_removed}')
                    filtered = [candidate for candidate in path_candidates if candidate not in to_be_removed]
                    filter(lambda candidate : candidate in to_be_removed, path_candidates)

                    ## PROBLEM: Some squares were counted double

                    print(f'path candidates after filter: {filtered}')

                    for path in filtered:
                        # right: path[dist down, dist right]

                        # Everything in try catch to not have to care about array bounds -> When I run out of bounds it was an invalid path anyways
                        try:
                            # recalulate right as basis!!
                            right = [top[0] + path[0], top[1] + path[1]]
                            print(f'right: {right}')
                            # check bottom
                            # bottom: path[dist down, - dist right]
                            bottom = [right[0] - path[1], right[1] + path[0]]
                            if bottom[0] < 0 or bottom[1] < 0:
                                continue
                            print(f'bottom: {bottom}')
                            if is_tree(rows[bottom[1]][bottom[0]]):
                                # check left
                                # left: path[- dist down, - dist right]
                                left = [bottom[0] - path[0], bottom[1] - path[1]]
                                if left[0] < 0 or left[1] < 0:
                                    continue
                                print(f'left: {left}')
                                if is_tree(rows[left[1]][left[0]]):
                                    # check back to top
                                    # top: path[- dist down, dist right]
                                    full_circle = [left[0] + path[1], left[1] - path[0]]
                                    print(f'full_circle: {full_circle}')
                                    if top == full_circle:
                                        print(f'top {top} equals circle {full_circle}')
                                        print('--')
                                        square_count = square_count + 1
                        except:
                            print(f'ran into error')
                            continue
        print("-----")
        return square_count

example_files = [
    #'../input/day_03_examples/diagonal/01.csv',
    #'../input/day_03_examples/diagonal/02.csv',
    #'../input/day_03_examples/diagonal/03.csv',
    #'../input/day_03_examples/diagonal/04.csv',
    '../input/day_03_examples/diagonal/05.csv',
    #'../input/day_03_examples/diagonal/06.csv',
    #'../input/day_03_examples/diagonal/07.csv',
    #'../input/day_03_examples/diagonal/08.csv',
]

example_solutions = [
    #1, 1, 1, 1, 
    6, 
    #6, 5, 196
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