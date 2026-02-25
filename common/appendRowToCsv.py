# -*- coding: utf-8 -*-
"""
Created on Thu Oct 10 15:08:35 2024

@author: JoshSimpson
"""

import csv
import re

# row is a list - this function will append one list as a row in a csv
# put each column value into the array and this script will write it 
# out as a row in a csv
#
# filename is just a string to name the file.
def appendRowToCsv(row, fileName):
    if not isinstance(row, list):
        print("provided 'row' is not a list.\n Please provide a list object")
        return
    
    if not isinstance(fileName, str):
        print("fileName must be a string with only alphanumeric characters a-z, A-Z or 0-9")
        return
    
    if not re.search("^[a-zA-Z0-9-_]+$",fileName):
        print("fileName must be a string with only alphanumeric characters a-z, A-Z or 0-9")
        return
    
    with open(f'{fileName}.csv',"a",newline='') as csvfile:
        myCsvFile = csv.writer(csvfile)
        myCsvFile.writerow(row)
    
    return