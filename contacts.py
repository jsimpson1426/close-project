# -*- coding: utf-8 -*-
"""
Created on Tue Feb 24 15:51:26 2026

@author: Josh Simpson
"""

import os
import requests as req

def getContacts():
    username = os.getenv("CLOSE_API_KEY")
    password = ""
    url = "https://api.close.com/api/v1/contact"
    
    response = req.get(url,auth=(username,password))
    
    if response.status_code > 199 and response.status_code < 300:
        return response.json()
    else:
        print(f"an error occurred: {response.status_code}")
        return response.status_code
