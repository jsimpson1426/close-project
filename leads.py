# -*- coding: utf-8 -*-
"""
Created on Tue Feb 24 15:34:11 2026

@author: Josh Simpson
"""

import os
import requests as req

from common.appendRowToCsv import appendRowToCsv

# This retrieves the leads in via the Close API
# This ended up not being used
def getLeads():
    username = os.getenv("CLOSE_API_KEY")
    password = ""
    url = "https://api.close.com/api/v1/lead"
    
    response = req.get(url,auth=(username,password))
    
    if response.status_code > 199 and response.status_code < 300:
        return response.json()
    else:
        print(f"an error occurred: {response.status_code}")
        return response.status_code
    
# Given Lead Data as input, create a new Lead via the Close API
def createLead(data):
    
    username = os.getenv("CLOSE_API_KEY")
    password = ""
    url = "https://api.close.com/api/v1/lead"
    
    response = req.post(url,auth=(username,password),json=data)
    
    if response.status_code > 199 and response.status_code < 300:
        return response
    else:
        errString = f"an error occurred: {response.status_code}"
        print(errString)
        appendRowToCsv([response.content], "errorLogger")
        return response
    
    return

# This creates a new Custom Lead Field via the Close API
# This ended up not being used
def createCustomLeadField(valueName,valueType):
    
    username = os.getenv("CLOSE_API_KEY")
    password = ""
    url = "https://api.close.com/api/v1/custom_field/lead/"
    
    data = {
        "name": valueName,
        "type": valueType
    }
    
    response = req.post(url,auth=(username,password),json=data)
    
    if response.status_code > 199 and response.status_code < 300:
        return response.json()
    else:
        print(f"an error occurred: {response.status_code}")
        return response.status_code
    
    return