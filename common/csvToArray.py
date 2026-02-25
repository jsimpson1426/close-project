# -*- coding: utf-8 -*-
"""
Created on Mon Sep 23 10:36:43 2024

convert a csv into a list of indexed objects

@author: Josh Simpson
"""

import csv

# Read a csv file an add the data to an array of dictionaries
# where the headers of the columns are the indices of the dictionaries
def csvToArray(filename):
    
    data = []
    with open(filename, encoding="utf-8-sig") as csvfile:
        dict_reader = csv.DictReader(csvfile)
        for row in dict_reader:
            data.append(row)
            
    return data