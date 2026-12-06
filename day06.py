# adventofcode2026
# crushallhumans
# puzzle N
# 12/n/2026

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
TEST_INPUT_STRING_ONE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
TEST_INPUT_STRING_TWO = TEST_INPUT_STRING_ONE
TEST_ONE_RESULT = 6
TEST_TWO_RESULT = 7777


def reprocess_input(param_set):
    if isinstance(param_set,str):
        l = []
        l = [input_line.strip() for input_line in param_set.splitlines()]
        linkages = []
        linkages_by_node = {}
        linkages_by_node_iterated = {}
        for i in l:
            dash = i.index('-')
            a = i[0:dash]
            bs = i[dash+1:]
            b = set(bs.split(','))
            linkages.append([a,b])
            linkages_by_node[a] = b
        for k,v in linkages_by_node.items():
            if k not in linkages_by_node_iterated:
                linkages_by_node_iterated[k] = set()
            for j in v:
                if j not in linkages_by_node_iterated:
                    linkages_by_node_iterated[j] = set()
                linkages_by_node_iterated[k].add(j)
                linkages_by_node_iterated[j].add(k)
        return {
            'lbn':linkages_by_node,
            'lbni':linkages_by_node_iterated,
            'lraw':linkages
        }


def one_star(param_set, reprocessed = False, is_two_star = False):
    if not is_two_star: print("---------------one_star--------------------")
    param_set = param_set if reprocessed else reprocess_input(param_set)
#    P(param_set['lbni'])
#    for k,v in dict(sorted(param_set['lbni'].items(), key=lambda item: len(item[1]))).items():
#        P(k,len(v))        

    whittling_keys = copy.deepcopy(param_set['lbni'])

    outer = set()
    outer_lengths = [2,3]
    c = 0
    while len(whittling_keys) > 1:
        inner = set()
        P(len(whittling_keys))
        for k,v in whittling_keys.items():
            v = sorted(v)
            v_in_outer = False
            for i in v:
                if i in outer:
                    v_in_outer = True
            if (len(v) in outer_lengths) or v_in_outer:
                inner.add(k)
        for i in inner:
            whittling_keys.pop(i)
        if outer_lengths == [2,3]:
            outer_lengths = [0]
        P('run',c,len(inner))
        c += 1
        outer = copy.deepcopy(inner)

    return int(list(whittling_keys.keys())[0])

def two_star(param_set, reprocessed = False):
    print("---------------two_star--------------------")
    param_set = param_set if reprocessed else reprocess_input(param_set)

    # for LBNI, find the 4 corners (len 2)
        # from the list of 3's, attach 2 each to each corner (8 3's total)
        # extend from these for the rest of the 3s into a coordinate square (first 'inner')
            # extend boolean: connects to prior and exactly one other 3
        # inner to outer
            # for each ring of 4's, find the 4 which connect to two in 'outer' (corners)
            # extend from these 
                # extend boolean: connects to prior and exactly one outer
            # build inner
            # repeat flipping inner for outer


    # for 1,2,3, find the coordinate transform from their current to:
        # transform is flips and rotations
        #'1':(47,30),
        #'2':(29,59),
        #'3':(56,35)
    # find the transform that is the same between all 3, and apply to coordinate 2026

# # Orthogonal Procrustes from Gemini:
# import numpy as np

# # Grid dimensions (e.g., 10 columns x 8 rows, indexed 0..9 and 0..7)
# W, H = 10, 8

# # Known reference points from the grid before and after the flip/rotation
# # (Use at least 2 non-collinear points, such as two corners)
# src_refs = np.array([[0, 0], [9, 0]], dtype=np.float64)
# dst_refs = np.array([[7, 0], [7, 9]], dtype=np.float64)  # Example: 90° CW rotation

# # 1. Calculate centers (swap W and H for dst if dimensions rotated)
# c_src = np.array([(W - 1) / 2.0, (H - 1) / 2.0])
# c_dst = np.array([(H - 1) / 2.0, (W - 1) / 2.0])  # Use c_src if grid wasn't rotated 90°/270°

# # 2. Solve Orthogonal Procrustes on centered points
# U, _, Vt = np.linalg.svd((src_refs - c_src).T @ (dst_refs - c_dst))
# Q = Vt.T @ U.T

# # 3. Transform your single target point
# target_pt = np.array([2, 3], dtype=np.float64)
# new_pt = Q @ (target_pt - c_src) + c_dst

# # Round to nearest integer grid index
# print("New grid coordinate:", np.rint(new_pt).astype(int))



    #return one_star(param_set,True)
    #param_set = reprocess_input(param_set)
    c = 7777
    #for i in param_set:
    #    continue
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
        DEBUG = True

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
