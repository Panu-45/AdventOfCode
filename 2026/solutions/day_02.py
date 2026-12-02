# Example Input
test_strings = ['obbvb', 'roygbv', 'vbgyor', 'vvvvvv']
expected_solutions = [16, 11, 30, 35]

# My input
input_string = 'robvbvoovbrbrrgbovgbgorgobobgogobbbrrboovrrorrrrrbgrgorbrvororbroobbbooovogrbogbrbbgrborovvooooboorbbbrbbbrbvbvobbbbbbrroogrobvvrbbbrogrbvrborrvvrobbbgbgbororrrvorrvbbbobbrvvogboroobborroogrbbbogoborborbrvrbovboovbvoobobgvbvgrobbrrborrvooovgbrrvobbbooobrrovovvbrovovrrboooroobrrbboboogogvroorborvbrorovrboooroborvrvrobbboobvooovbborvrovbooobbvoobbrobrvvovrbgrobrbrobobrbvorvrogbgvovbbgvroogbogbvrobvooggbooooooororggrbrbbrovvobvogobgoororogbrobboobrgrgoobrrorrorogbrrrvrbrbrrrrrvrrbvorborgrrrrorbvbbrbogovboooooggbooorbogrorobrgvrroogororororgggrbovoggoogbbobbgvrbobgrbvorgbrvogggrorrogrrvogorvrovogoobvobvbvvbbvgbogoobbbobgbrrobrbvboboobbvvbrgrgboorggbroovvgbbbrobovbgboobgrbrbrovrbgoobrbbgooborgbobrrvbrgvboobrorgooroovrobbrbobbobbvoobobbobgbvoobobborogrbgoooobbbbbgobborggrvboorrvvvoobovgrobvbrbobvvgobbvobvrvbbrrgboogvboobbobvbogvrobobogrgborobbbbrobrbbboogrbrgobrorbgbvvgobrrorbobbgbvogoborbvgvvbbbvorgrrorborobboborbbboorvoovvbrbgbrobrrobrogvvoorroboobrrbrrgrgvvrrvbvroroobbrorboogrrgorvboobrvgbobbvbgvvbrvoooboovr'


def map_char_position(char):
    match(char):
        case 'r':
            return 0
        case 'o':
            return 1
        case 'y':
            return 2
        case 'g':
            return 3
        case 'b':
            return 4
        case 'v':
            return 5


def calculate_distance(prev_pos, new_pos):
    if (prev_pos == new_pos):
        return 6
    if(new_pos > prev_pos):
        # calculate distance forward
        return new_pos - prev_pos
    # calculate distance to loop
    dist = 6 - prev_pos
    # add distance to next
    return dist + new_pos


def calculate_solution(program):
    solution = 0
    current_position = 0

    for char in program:
        new_pos = map_char_position(char)
        distance = calculate_distance(current_position, new_pos)
        solution = solution + distance
        current_position = new_pos

    return solution


# Testing
for index, example_string in enumerate(test_strings):
    solution = calculate_solution(example_string)
    correctness = solution == expected_solutions[index]
    print(f'Example {index}: runs {correctness} with result {solution} to program {example_string} expected {expected_solutions[index]}')


# My solution
solution = calculate_solution(input_string)
print(f'Input has result {solution}')


# Part 2

print("PART 2")

# Example Input
test_strings = ['rybryb', 'vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv']
expected_solutions = [32, 33, 55, 103]
freq_solutions = [0, 5, 1, 0]


def calc_instruction_pool(program):
    pos_pool = dict({
        0:0,
        1:0,
        2:0,
        3:0,
        4:0,
        5:0
    })

    for char in program:
        pos = map_char_position(char)
        prev_count = pos_pool[pos]
        new_count = prev_count + 1
        pos_pool[pos] = new_count

    return pos_pool

def find_freq_pos(pos_pool):
    #print(f'finding freq for {pos_pool}')
    highest = 0
    high_pos = -1
    for pos in pos_pool:
        #print(f'evaluating: {pos}')
        eval_value = pos_pool[pos]
        if eval_value > highest:
            #print(f'evaluating value: {eval_value}')
            high_pos = pos
            highest = eval_value
        #print(f'highest pos now: {high_pos}')
        #print(f'highest val now: {highest}')
    if high_pos == -1: 
        print("ERROR high pos")
    return high_pos

def pool_has_remaining_pos(pos_pool):
    count = 0
    for value in pos_pool.values():
        count = count + value

    return count != 0


possible_positions=[0, 1, 2, 3, 4, 5]

def calc_best_distances(pos):
    return sorted(possible_positions, key=lambda next: calculate_distance(pos, next), reverse=True)


def calc_position_matrix():
    pos_matrix = dict()
    for pos in possible_positions:
        pos_matrix[pos] = calc_best_distances(pos)
    return pos_matrix


position_matrix = calc_position_matrix()
print(f'Position Matrix: {position_matrix}')

def calc_max_distance(program):
    print(f'Calculating distance for program {program}')
    pos_pool = calc_instruction_pool(program)
    print(f'Position Pool: {pos_pool}')

    dist = 0
    current_pos = 0 # The robot starts at a red waypoint
    count = 0

    # Pick the position that has the highest number as start and remove it from pool
    #high_pos = find_freq_pos(pos_pool) # Tested to be correct
    #current_pos = high_pos
    #prev_count = pos_pool[high_pos]
    #new_count = prev_count - 1
    #pos_pool[high_pos] = new_count

    position_sting = str(current_pos)

    #print(f'Entering while with pos_pool {pos_pool} and start pos {current_pos}')

    while count < 10000:
        # Emergency break from infinite loop
        count = count + 1

        best_positions = position_matrix[current_pos]
        #print(f'calculated best positions {best_positions} for current pos {current_pos}')
        for pos in best_positions:
            pool_count = pos_pool[pos]
            #print(f'evaluating pos {pos} with count {pool_count}')
            if pool_count > 0 :
                # add to distance
                #print(f'previous distance {dist}')
                dist = dist + calculate_distance(current_pos, pos)
                #print(f'updated distance {dist}')
                # update current pos
                current_pos = pos
                position_sting = position_sting + str(current_pos)
                # remove used position from pool
                new_count = pool_count - 1
                pos_pool[pos] = new_count
                break

        if not pool_has_remaining_pos(pos_pool):
            count = 100000

    #print(f'Ordered Positions to: {position_sting}')
    return dist


# Testing
for index, example_string in enumerate(test_strings):
    solution = calc_max_distance(example_string)
    correctness = solution == expected_solutions[index]
    print(f'Example {index}: runs {correctness} with result {solution} to program {example_string} expected {expected_solutions[index]}')


solution = calc_max_distance(input_string)
print(f'Input has result {solution}')


# Test freq position
print("Freq Pos Test")
for index, example_string in enumerate(test_strings):
    pos_pool = calc_instruction_pool(example_string)
    solution = find_freq_pos(pos_pool)
    correctness = solution == freq_solutions[index]
    print(f'Example {index}: runs {correctness} with result {solution} to program {example_string} expected {freq_solutions[index]}')



# Test while condition
print("While Pos Test")
empty_pos_pool = dict({
    0:0,
    1:0,
    2:0,
    3:0,
    4:0,
    5:0
})

one_pos_pool = dict({
    0:0,
    1:0,
    2:0,
    3:1,
    4:0,
    5:0
})

many_pos_pool = dict({
    0:1,
    1:1,
    2:4,
    3:5,
    4:3,
    5:5
})

empty_pool_result = pool_has_remaining_pos(empty_pos_pool)
one_pool_result = pool_has_remaining_pos(one_pos_pool)
many_pool_result = pool_has_remaining_pos(many_pos_pool)

print(f'Empty Test: {empty_pool_result}')
print(f'one Test: {one_pool_result}')
print(f'many Test: {many_pool_result}')




