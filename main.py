# -*- coding: utf-8 -*-
"""
Created on Tue Feb 24 13:50:48 2026

@author: Josh Simpson
"""

import re
import validators
import datetime

from leads import createLead

from common.csvToArray import csvToArray
from common.appendRowToCsv import appendRowToCsv

# This is a helper function to determine whether or not our phone number is valid
def validatePhoneNumber(phoneNumber):
    regex = r"^\+\d{1,3}-\d{3}-\d{3}-\d{4}$"
    result = re.match(regex, phoneNumber)
    if result:
        return True
    else:
        return False
        

# This is a helper function to determine whether or not our email is valid
# Note: validators will return a validation error if the string isn't a valide
# email. This function allows for a clean True/False output
def validateEmail(email):
    if validators.email(email):
        return True
    else:
        return False
    
# This is a helper function to remove '$' and ',' from the revenue
# This is done so that the value goes to Close as a number rather than a string
def sanitizeRevenue(revenue):
    if revenue == "":
        return None
    result = revenue.replace("$","")
    result = result.replace(",","")
    return result

# This is a helper function to convert the date to a format that works 
# with the Close API
def convertDate(startDate):
    if startDate == "":
        return None
    day,month,year = startDate.split(".")
    dateTimeVal = datetime.datetime(int(year),int(month),int(day))
    return dateTimeVal.strftime("%Y-%m-%d")
    
# This function is used to upload contacts and leads to close
def main():
    
    contacts = csvToArray("inputFile.csv")
    
    #these represent the custom fields for revenue and founded date
    customLeadFields = {
        "custom.Company Founded": "custom.cf_0I8Laun7M37PZrxwsr6ivglv26XwmjJdxCZyNNs2KPP",
        "custom.Company Revenue": "custom.cf_r17SgiZQT0MWgI6DCiFk0tkBThEfn2Nett8w6jM0BRj"
    }
    
    # This variable will be used to keep track of the companies/leads that need to be created
    companies = {}
    
    for contact in contacts:
        
        # If a lead hasn't been added to the 'companies' list yet, it must be added
        # to the list along with its associated data
        if contact['Company'] not in companies:
            
            
            companyData = {
                "name": contact['Company'],
                "contacts": [],
                customLeadFields["custom.Company Founded"]: convertDate(contact["custom.Company Founded"]),
                customLeadFields["custom.Company Revenue"]: sanitizeRevenue(contact["custom.Company Revenue"])
                
            }
            
            # Only add the 'addresses' index to the dict if a state is available
            # Otherwise we will receive a 400 error when we run 'createLead()'
            if contact["Company US State"] != "":
                companyData["addresses"] = [{"state": contact["Company US State"]}]
            
            # add the company data to the dict, where the company name is the index
            companies[contact['Company']] = companyData
        
        
        # Split up the emails and validate the formatting
        # Remove any invalid emails
        startEmails = contact['Contact Emails'].split("\r\n")
        
        for email in startEmails:
            if validateEmail(email) == False:
                startEmails.remove(email)
        
        contactEmails = []
        
        # Format the emails for the Close API
        for email in startEmails:
            emailData = {
                "type": "office",
                "email": email
            }
            contactEmails.append(emailData)
            
            
        # Same as with the emails. 
        # Split up the phone numbers and validate the formatting
        # Remove any invalid phone numbers
        startPhones = contact['Contact Phones'].split("\r\n")
        
        for phone in startPhones:
            if validatePhoneNumber(phone) == False:
                startPhones.remove(phone)
                
        contactPhones = []
        
        # Format the phone number for the Close API
        for phone in startPhones:
            phoneData = {
                "type": "office",
                "phone": phone
            }
            contactPhones.append(phoneData)
        
        # ensure an empty array for 'contact' if no contact information is provided
        # Otherwise we will receive a 400 error when we run 'createLead()'
        if contact['Contact Name'] == "" and contactPhones == [] and contactEmails == []:
            companies[contact['Company']]['contacts'] = []
        else:
            contactData = {
                "name": contact['Contact Name'].title(),
                "emails": contactEmails,
                "phones": contactPhones
            }
            
            companies[contact['Company']]['contacts'].append(contactData)
        
    # For each of our companies, we create a new lead with the associated contacts
    for company in companies.values():
        try:
            response = createLead(company)
            
            # If we run into errors, log the error and the company in a separate file
            if response.status_code != 200:
                errString = f"issue creating lead for {company['name']}"
                print(f"issue creating lead for {company['name']}")
                appendRowToCsv([errString], "errorLogger")
                
        except Exception as e:
            errString = f"issue creating lead for {company['name']}: {e}"
            print(f"issue creating lead for {company['name']}")
            appendRowToCsv([errString], "errorLogger")
                
    # return our company data for validation and debugging purposes
    return companies


companies = main()


























