The purpose of this script is to create leads in Close given the input file named 'inputFile.csv'.

to run this script you must install the validators package:

    pip install validators

Once that is installed, run 'main.py':

    python main.py

Note: ensure the 'inputFile.csv' is in the same folder as 'main.py'

This script utilizes some validating functions to make sure:

- Phone numbers are complete and formatted properly
- Emails are valid
- Revenue data is consistent and formatted properly
- Dates are formatted as date values in Close for sorting/filtering purposes

Any data that didn't pass these validating function was removed. Where possible, Leads and Contacts were still added with the remaining valid data.

The main function goes through the contacts and compiles a unique list of Companies. Once the list of companies has been compiled, it goes through each company and associates the contacts with their respective company. Once the contacts are associated with their respective companies, we submit the data to Close via the API. If any errors occur, we log them in a separate file so that we can investigate any issues moving forward.
