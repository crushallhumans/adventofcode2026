# adventofcode2026
# crushallhumans
# puzzle 2
# 12/02/2026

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
from functools import reduce
from functools import cache
from itertools import chain
from collections import Counter
from multiprocessing import Pool
pp = pprint.PrettyPrinter()

CHALLENGE_YEAR = '2026'
DEBUG = False
TEST_INPUT_STRING_ONE = """
"""
TEST_CASES_ONE = {
    'obbvb':16,
    'roygbv':11,
    'vbgyor':30,
    'vvvvvv':35
}
TEST_CASES_TWO = {
    'rybryb':32,
    'rvvvbg':33,
    'groovyyoyo':55,
    'roygbvroygbvroygbv':103
}
TEST_INPUT_STRING_TWO = TEST_INPUT_STRING_ONE
TEST_ONE_RESULT = 8888
TEST_TWO_RESULT = 7777


def reprocess_input(param_set):
    return param_set
    if isinstance(param_set,str):
        l = []
        l = [input_line.strip() for input_line in param_set.splitlines()]
        param_set = l
    return param_set    

def build_distances(sequence):
    distances = {}
    d = len(sequence)
    for i in sequence:
        c = 0
        before = True
        for j in sequence:
            if i != j and not before:
                distances[i + '_' + j] = c
            elif i == j:
                distances[i + '_' + j] = len(sequence)
                before = False
                c = 0
            else:
                distances[i + '_' + j] = c + d
            c += 1
        d -= 1
    return distances


def one_star(param_set, is_two_star = False):
    if not is_two_star: print("---------------one_star--------------------")
    distances = build_distances('roygbv')
    c = 0
    start = 'r'

    if is_two_star:
        P(param_set)
        inner_start = start
        reordered_param_set = ''
        char_counts = dict(Counter(param_set))

        for i in param_set:
            possible_distances = {}
            for k,v in char_counts.items():
                if v > 0:
                    possible_distances[k] = distances[inner_start + '_' + k]

            sorted_counts = dict(sorted(possible_distances.items(), key=lambda item: item[1], reverse=True))
            furthest = list(sorted_counts.keys())[0]

            reordered_param_set += '' + furthest
            inner_start = furthest
            char_counts[furthest] -= 1
            P(reordered_param_set)

        param_set = reordered_param_set

    for i in param_set:
        k = start + '_' + i
        x = distances[k]
        c += x
        start = i
    return c

def two_star(param_set):
    print("---------------two_star--------------------")
    return one_star(param_set,True)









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
    global DEBUG
    DEBUG = True

    def test_one_star(self):
        for i in TEST_CASES_ONE.items():
            self.assertEqual(
                one_star(i[0]),
                i[1]
            )

    def test_two_star(self):
        for i in TEST_CASES_TWO.items():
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
        ret = one_star(input_set)
        print (ret)
        print ('elapsed:',(time.time() * 1000) - start,'ms')

        start = (time.time() * 1000)
        ret = two_star(input_set)
        print (ret)
        print ('elapsed:',(time.time() * 1000) - start,'ms')
    except Exception as e:
        print(e)
