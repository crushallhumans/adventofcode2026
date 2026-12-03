# adventofcode2026
# crushallhumans
# puzzle 3
# 12/03/2026

import os
import re
import sys
import math
import unittest
import socket
import hashlib
import pprint
import random
import time
import copy
from functools import reduce
from functools import cache
from itertools import chain
from multiprocessing import Pool
pp = pprint.PrettyPrinter()

CHALLENGE_YEAR = '2026'
DEBUG = False
TEST_INPUT_STRING_ONE = """
"""
TEST_INPUT_STRING_TWO = TEST_INPUT_STRING_ONE
TEST_CASES_ONE = [

["""#####
#####
#####
#####
#####""",30],

["""#...#
.....
.....
.....
#...#""",1],

[""".#..#
.....
.....
.#..#""",1],

[""".....
.....
.....
.##..
.##..
.....""",1],

["""#.###
.##.#
##.##
.#.#.
.##.#""",1],

["""#..#
.##.
.##.
#..#""",2],

["""#...#
.....
..#.#
.....
#.#.#""",2],

["""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",2],

[""".##..
.##.#
.....
#.##.
..##.""",2],

["""#.#.#
.....
#.#.#
.....
#.#.#""",5]
]

TEST_CASES_TWO = [

["""#...#
.....
.....
.....
#...#""",1],

[""".#...
....#
.....
#....
...#.""",1],

["""..#..
.....
#...#
.....
..#..""",1],

["""....#..
.......
#......
.......
......#
.......
..#....""",1],

["""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",6],

["""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",6],

["""#.###
.##.#
##.##
.#.#.
.##.#""",5],

["""#######
#######
#######
#######
#######
#######
#######""",196]
]

TEST_ONE_RESULT = 8888
TEST_TWO_RESULT = 7777

# copying this bad boy in from my 2021 solutions
class CartesianTheater():
    # max_x = -1
    # max_y = -1
    # points = {}
    # inited = False
    # max_steps = 0
    # rows = []
    # cols = []
    # start = (0,0)
    # cardinal_directions = []
    def __init__(self):
        self.max_x = 0
        self.max_y = 0
        self.points = {}
        self.rows = []
        self.cols = []
        self.max_steps = 0
        self.inited = False
        self.start = (0,0)
        self.cardinal_directions = [
            (0,-1), # N
            (1, 0), # E
            (0, 1), # S
            (-1,0), # W
        ]

    def __str__(self):
        return self.stringify()
    
    def stringify(self, show_steps = False, show_path_only = False, show_inner_points = False):
        if not self.inited:
            return "need at least one row or point"

        s = ''
        for i in range(0,self.max_y):
            for j in range(0,self.max_x):
                match = (j,i)
                if not match in self.points.keys():
                    s += '*'
                else:
                    if show_steps or show_path_only:
                        if self.points[match][0] == 'S':
                            s += 'S'
                        elif self.points[match][1] > 0:
                            # add termcolor set escape sequence here (calc from match[1] val along spectrum)
                            s += str(self.points[match][1] if not show_path_only else self.points[match][0])
                            # add termcolor reset escape sequence here
                        elif self.points[match][1] == -1:
                            s += "\x1b[48;2;255;0;0m$\x1b[0m"
                        else:
                            s += '.'
                    else:
                        s += str(self.points[match][0])
            s += "\n"
        if show_steps: s += "(steps shown)\n"
        s += "\n"

        return s

    def add_row(self,i):
        self.rows.append(list(i))
        if not self.max_x:
            self.max_x = len(list(i))
        self.max_y += 1
        self.inited = True

    def add_point(self,i,s = '#'):
        self.points[i] = s

    def build_cols(self):
        for i in range(0,self.max_x):
            col = []
            for j in self.rows:
                col.append(j[i])
            self.cols.append(col.copy())

    def build_points(self):
        c = 0
        for i in self.cols:
            d = 0
            for j in i:
                self.points[(c,d)] = [j,0]
                if j == 'S':
                    self.points[(c,d)] = [j,1]
                    self.start = (c,d)
                d += 1
            c += 1

    def add_coords(self,a,b):
        return tuple(map(sum,zip(a,b)))




def reprocess_input(param_set):
    if isinstance(param_set,str):
        l = []
        l = [input_line.strip() for input_line in param_set.splitlines()]
        param_set = l
    coordinates = {}
    y = 0
    x = 0

    ct = CartesianTheater()
    for i in param_set[::-1]: # up and to the right
        ct.add_row(i)
        x = 0
        for j in i:
            if j == '#':
                coordinates[(x,y)] = True # Tuple hash keying FTW
            x += 1
        y += 1
    ct.build_cols()
    ct.build_points()
    P(ct)


    return {
        'coordinates':coordinates,
        'max_x':x,
        'max_y':y,
        'ct':ct
    }

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')


def one_star(param_set, reprocessed = False, is_two_star = False):
    if not is_two_star: print("---------------one_star--------------------")
    param_set = param_set if reprocessed else reprocess_input(param_set)
    P(param_set)
    c = 0
    largest_axis = max(param_set['max_x'],param_set['max_y'])
    
    for i in param_set['coordinates'].keys():
        test_x = i[0]
        test_y = i[1]
        for d in range(0, largest_axis):
            if (test_x + d) > param_set['max_x']-1: continue
            if (test_y + d) > param_set['max_y']-1: continue
            squared = {}
            t = [
                (test_x + d,    test_y),
                (test_x,        test_y + d),
                (test_x + d,    test_y + d)
            ]
            cct = None
            if DEBUG: cct = copy.deepcopy(param_set['ct'])
            if DEBUG: cct.add_point(i,'.')

            for tt in t:
                if DEBUG: cct.add_point(tt,'?')
                if tt in param_set['coordinates']:
                    squared[tt] = True
            if DEBUG: P(cct)
            if DEBUG: time.sleep(0.025)
            if DEBUG: clear_terminal()
            if len(squared.keys()) == 3:
                c += 1
    if DEBUG: P('SQUARES',c)
    if DEBUG: P(param_set['ct'])
    if DEBUG: time.sleep(1)
    return c

def generate_squares_from_vertex(start=(1, 2), width=10, height=12):
  """Generates all integer squares where `start` is a vertex.

  Assumes a 0-indexed grid: x in [0, width-1], y in [0, height-1].
  """
  x0, y0 = start
  squares = []

  # To avoid duplicate squares (since each vertex has two adjacent edges),
  # restrict the primary edge vector (dx, dy) to the first quadrant: dx > 0, dy >= 0.
  for dx in range(1, width):
    for dy in range(0, height):
      p1 = (x0, y0)
      p2 = (x0 + dx, y0 + dy)
      # Rotate vector (dx, dy) by 90 degrees counter-clockwise -> (-dy, dx)
      p3 = (x0 + dx - dy, y0 + dy + dx)
      p4 = (x0 - dy, y0 + dx)

      vertices = (p1, p2, p3, p4)

      # Keep the square only if all four corners lie inside the grid
      if all(0 <= x < width and 0 <= y < height for x, y in vertices):
        squares.append(vertices)

  return squares





def two_star(param_set, reprocessed = False):
    print("---------------two_star--------------------")

    param_set = param_set if reprocessed else reprocess_input(param_set)
    P(param_set)
    c = 0
    
    for i in param_set['coordinates'].keys():
        squares = generate_squares_from_vertex(start=i, width=param_set['max_x'], height=param_set['max_y'])
        for i in squares:
            exists = True
            for j in i:
                if j not in param_set['coordinates']:
                    exists = False
            if exists:
                c += 1

    return c










#---------------------------------------------------------
def P(*args, force = False, end = "\n"):
    if DEBUG or force:
        if not len([*args]):
            print('')
        else:
            if len([*args]) > 1:
                if end:
                    print(' '.join(str(x) for x in [*args]),end = end)
                else:
                    pp.pprint([*args])
            else:
                print([*args][0],end = end)


class testCase(unittest.TestCase):

    def test_one_star(self):
        global DEBUG
        DEBUG = False
        for i in TEST_CASES_ONE:
            self.assertEqual(
                one_star(i[0]),
                i[1]
            )

    def test_two_star(self):
        global DEBUG
        DEBUG = True
        for i in TEST_CASES_TWO:
            self.assertEqual(
                two_star(i[0]),
                i[1]
            )



if __name__ == '__main__':
    try:
        sys.argv[1]
        DEBUG = False

        username = 'crushing'
        challenge_path = 'Development/crushallhumans/adventofcode_bucket/adventofcode'
        m = hashlib.sha256()
        hostname = socket.gethostname()
        m.update(hostname.encode('utf8'))
        if (
            m.hexdigest() == 'ec7c98e2b47378ec88e1f9cce8d6ed91b9d616787c8a37023fd5c67cef1ff71f' or
            m.hexdigest() == '8d4305a1b8b8f9c0ca17cd8a6b7a4f8e708ed1552dc479922bc4bb03501489e8'
        ):
            username = 'conrad.rushing'
            challenge_path = 'toast/crushallhumans-repos/adventofcode'
        print ('hostname str :',hostname)
        print ('hostname hash:', m.hexdigest())

        filename_script = os.path.basename(__file__)
        print("---------------%s--------------------"%filename_script)
        filename = filename_script.split('.')[0]
        input_set = ()
        with open("/Users/%s/%s%s/inputs/%s.txt" % (username,challenge_path,CHALLENGE_YEAR,filename)) as input_file:
            input_set = reprocess_input(input_file.read())

        start = (time.time() * 1000)
        ret = one_star(input_set, True)
        print (ret)
        print ('elapsed:',(time.time() * 1000) - start,'ms')

        start = (time.time() * 1000)
        ret = two_star(input_set, True)
        print (ret)
        print ('elapsed:',(time.time() * 1000) - start,'ms')
    except Exception as e:
        print(e)
