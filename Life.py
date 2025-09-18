import sys
import os
import random
import time

#Game Variables
ALIVE = 1
DEAD = 0


def dead_state(width: int, height: int) -> list:
    return [[0] * width for _ in range(height)]


def random_state(width: int, height: int) -> list:
    state = dead_state(width, height)

    for i in range(height):
        for j in range(width):
            random_number = random.random()
            if random_number >= 0.5:
                cell_state = 0
            else:
                cell_state = 1
            state[i][j] = cell_state
    return state


def next_board_state(state: list) -> list:
    width, height = len(state[0]), len(state)
    next_state = dead_state(width, height)

    for y in range(height):
        for x in range(width):
            neighbours = 0
            if (x+1 < width):
                neighbours += state[y][x+1] #middle-right
                if (y > 0):
                    neighbours += state[y-1][x+1] #top-right
                if (y+1 < height):
                    neighbours += state[y+1][x+1] #bottom-right
            if (x > 0):
                neighbours += state[y][x-1] #middle-left
                if (y > 0):
                    neighbours += state[y-1][x-1] #top-left
                if (y+1 < height):
                    neighbours += state[y+1][x-1] #bottom-left
            if (y > 0):
                neighbours += state[y-1][x] # middle-top
            if (y+1 < height):
                neighbours += state[y+1][x] # middle-bottom

            if neighbours == 3:
                next_state[y][x] = ALIVE
            elif neighbours == 2 and state[y][x] == ALIVE:
                next_state[y][x] = ALIVE
            else:
                next_state[y][x] = DEAD
                
    return next_state
    

def render(state: list):
    # clear the console screen
    os.system('cls' if os.name == 'nt' else 'clear')

    width, height = len(state[0]), len(state)
    print("-"*(width+2))
    for i in range(height):
        print("-", end="")
        for j in range(width):
            if state[i][j] == ALIVE: print("#", end="")
            else: print(" ", end="")
        print("-")
    print("-"*(width+2))


def load_board_state(source: str) -> list:
    empty_state = []
    line_num = 0
    try:
        with open(source) as f:
            for line in f:
                empty_state.append([])
                for value in line:
                    if value == "1" or value == "0":
                        empty_state[line_num].append(int(value))
                line_num += 1
    except IOError:
            print("Cannot open file.")
            return False
    except:
            print("Usage: python life.py file_path")
            return False

    return empty_state


def get_int(text: str) -> int:
    while True:
        try:
            return int(input(text))
        except ValueError:
            print("Only integers are allowed")

 

if __name__ == "__main__":
    args = sys.argv
    if len(args) == 2:
        board = load_board_state(args[1])
        if board == False: exit
    else:
        width = get_int("Width: ")
        height = get_int("Height: ")
        board = random_state(width, height)

    while True:
        try:
            render(board)
            print("")
            board = next_board_state(board)
            time.sleep(0.5)
        except KeyboardInterrupt:
            print("Exiting.")
            break

    """
    # TEST 1: dead cells with no live neighbors
    # should stay dead.
    init_state1 = [
        [0,0,0],
        [0,0,0],
        [0,0,0]
    ]
    expected_next_state1 = [
        [0,0,0],
        [0,0,0],
        [0,0,0]
    ]
    actual_next_state1 = next_board_state(init_state1)

    if expected_next_state1 == actual_next_state1:
        print("PASSED 1")
    else:
        print("FAILED 1!")
        print("Expected:")
        print(expected_next_state1)
        print("Actual:")
        print(actual_next_state1)


    # TEST 2: dead cells with exactly 3 neighbors
    # should come alive.
    init_state2 = [
        [0,0,1],
        [0,1,1],
        [0,0,0]
    ]
    expected_next_state2 = [
        [0,1,1],
        [0,1,1],
        [0,0,0]
    ]
    actual_next_state2 = next_board_state(init_state2)

    if expected_next_state2 == actual_next_state2:
        print("PASSED 2")
    else:
        print("FAILED 2!")
        print("Expected:")
        print(expected_next_state2)
        print("Actual:")
        print(actual_next_state2)"""
