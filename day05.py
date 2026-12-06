# adventofcode2026
# crushallhumans
# puzzle 5
# 12/06/2026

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
from itertools import chain, permutations, product
from multiprocessing import Pool
pp = pprint.PrettyPrinter()

CHALLENGE_YEAR = '2026'
DEBUG = False
TEST_INPUT_STRING_ONE = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
TEST_INPUT_STRING_TWO = TEST_INPUT_STRING_ONE
TEST_ONE_RESULT = 4268
TEST_TWO_RESULT = 35332647


def reprocess_input(param_set):
    if isinstance(param_set,str):
        l = []
        l = [input_line.strip() for input_line in param_set.splitlines()]
        param_set = l[0].split(' ')
    return param_set    


def execute_instructions(i, test_num = None):
    val = 0

    if test_num is not None:
        val = test_num
    else:
        # if there are no [A] or [A->B] instructions in the set, the return is 0
        zero_check = ''.join(i)
        if (
            ('[0' not in zero_check) and
            ('[1' not in zero_check) and
            ('[2' not in zero_check) and
            ('[3' not in zero_check) and
            ('[4' not in zero_check) and
            ('[5' not in zero_check) and
            ('[6' not in zero_check) and
            ('[7' not in zero_check) and
            ('[8' not in zero_check) and
            ('[9' not in zero_check)
        ):
            return 0

    # process instructions in order
    val_prior = val
    for inst in i:
        inst = inst[1:-1]
        P(inst)

        # arbitrary instructions
        if inst == 'bksp':
            val = str(val)[0:-1]
            if not val:
                val = 0
            else:
                val = int(val)
        elif inst == 'oct':
            val = int(oct(val)[2:])

        # value-based instructions
        else:
            if '->' in inst:                # replace
                x = inst.index('->')
                a = inst[0:x]
                b = inst[x+2:]
                P(a,b)
                strval = str(val)
                newval = list(strval)
                for idx,char in enumerate(strval):
                    P(idx,char)
                    if char == a:
                        newval[idx] = b
                val = int(''.join(newval))
            elif '/' in inst:               # divide
                x = inst.index('/')
                a = int(inst[x+1:])
                val = math.floor(val / a)
            elif '*' in inst:               # multiply
                x = inst.index('*')
                a = int(inst[x+1:])
                val = val * a
            else:                           # append
                a = int(inst)
                if not val:
                    val = a
                else:
                    val = int(str(val) + '' + str(a)) 
        P(val)
    return val if len(str(val)) < 5 else val_prior

def one_star(param_set, reprocessed = False, is_two_star = False):
    if not is_two_star: print("---------------one_star--------------------")
    param_set = param_set if reprocessed else reprocess_input(param_set)
    number_hash = {}
    c = 0
    for i in list(product(param_set, repeat=3)): # need product not permutations
        P(i)
        x = execute_instructions(i)
        if x not in number_hash:
            number_hash[x] = True
            c += x
            P('***', x,i)
    P(sorted(number_hash.keys()))
    return c

def two_star(param_set, reprocessed = False):
    print("---------------two_star--------------------")
    param_set = param_set if reprocessed else reprocess_input(param_set)
    #return one_star(param_set,True)
    param_set = reprocess_input(param_set)
    result_set = set()
    queue = [0]
    c = 0
    while len(queue) > 0:
        test_num = queue.pop()
        for i in param_set:
            result_num = execute_instructions([i], test_num)
            P('result',result_num)
            if result_num not in result_set:
                result_set.add(result_num)
                queue.append(result_num)
        P('done',c)
        c += 1

    return sum(result_set)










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
