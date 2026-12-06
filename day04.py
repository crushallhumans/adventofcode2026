# adventofcode2026
# crushallhumans
# puzzle 4
# 12/04/2026 - 12/06/2026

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
from itertools import chain, permutations
from multiprocessing import Pool
pp = pprint.PrettyPrinter()

CHALLENGE_YEAR = '2026'
DEBUG = False
TEST_INPUT_STRING_ONE = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
TEST_INPUT_STRING_TWO = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
TEST_ONE_RESULT = 16
TEST_TWO_RESULT = 16


def reprocess_input(param_set):
    if isinstance(param_set,str):
        l = []
        l = [input_line.strip() for input_line in param_set.splitlines()]
        param_set = l
    return param_set    


def minimum_instructions(barcode_input):
    P(barcode_input)
    possible_values = {}
    contains_q = []
    for idx,i in enumerate(barcode_input):
        if i != '?':
            possible_values[i] = True
        else:
            contains_q.append(idx)

    possible_values_trimmed = ''.join(list(possible_values.keys()))
    P(possible_values_trimmed)
    
    P('possible_values',len(possible_values_trimmed))
    P('? idx',contains_q)
    if len(possible_values_trimmed) <= 1:
        return 1 
            # len 0, return early, any all-? string can be produced with a single instruction    
            # len 1, return early, any string with only one possible value and any number of ? can be produced with a single instruction    
    else:
        return process_string(barcode_input, contains_q)


def process_string(barcode_input, cq):
    bc_len = len(barcode_input)

    for i in range(1,bc_len): # all lengths of repeating fragments
        fragment = [None] * i
        repeats = True
        for j in range(bc_len): # test whole barcode against fragment, building as we go
            bc_char = barcode_input[j]
            P(i,j,fragment, bc_char)
            if bc_char == '?':
                continue # no need to test, always matches

            position_modulo = j % i #### I stil need to grok this move

            if not fragment[position_modulo]: # uninitialized
                fragment[position_modulo] = bc_char
            elif fragment[position_modulo] != bc_char: # no match
                repeats = False
                break
        if repeats:
            P('repeats',fragment)
            return i
        
    return bc_len

    # for k in range(bc_len):
    #     for instructions_length in range(1, bc_len):
    #         P('building at',k, k+instructions_length)
    #         test_fragment = barcode_input[k:k+instructions_length]
    #         P(test_fragment)
    #         repeats = True

    #         for j in range(k+instructions_length, bc_len, instructions_length):
    #             end_idx = min(bc_len, j+instructions_length)
    #             P('testing at',j,end_idx)
    #             next_fragment = barcode_input[j:end_idx]
    #             P(next_fragment)
    #             nllen = len(next_fragment)

    #             if test_fragment[0:nllen] != next_fragment:
    #                 repeats = False
    #                 break
    #         if repeats:
    #             P('---- ! repeats at', instructions_length, test_fragment)
    #             bc_len = instructions_length
    #             break
    #     if repeats:
    #         break

    return bc_len

def one_star(param_set, reprocessed = False, is_two_star = False):
    if not is_two_star: print("---------------one_star--------------------")
    param_set = param_set if reprocessed else reprocess_input(param_set)
    c = 0

    for i in param_set:
        c += minimum_instructions(i)
    return c

def two_star(param_set, reprocessed = False):
    print("---------------two_star--------------------")
    param_set = param_set if reprocessed else reprocess_input(param_set)
    param_set = "".join(line.rstrip("\r\n") for line in param_set)
    c = minimum_instructions(param_set)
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
    global DEBUG
    DEBUG = True

    def test_one_star(self):
        self.assertEqual(
            one_star(TEST_INPUT_STRING_ONE),
            TEST_ONE_RESULT
        )

    def test_two_star(self):
        self.assertEqual(
            two_star(TEST_INPUT_STRING_TWO),
            TEST_TWO_RESULT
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
