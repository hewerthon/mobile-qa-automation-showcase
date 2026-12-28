import os
import json
from bs4 import BeautifulSoup
from lxml import etree
import pandas as pd
#import HTML

currentDirectory = os.getcwd()
print(currentDirectory)

with open(currentDirectory+"/Reports/ios-report-settings-part1.html", "r") as file:
    html = file.read()
    # print(html)
    soup = BeautifulSoup(html, "html.parser")

    for total_test in soup.select("body:nth-child(2) > p:nth-child(7)"):
        total_test_strip = total_test.text.strip()
        print(total_test_strip)

    for total_passed in soup.find_all("span", class_="passed"):
        total_passed_strip = total_passed.text.strip()
        print(total_passed_strip)

    for total_skipped in soup.find_all("span", class_="skipped"):
        total_skipped_strip = total_skipped.text.strip()
        print(total_skipped_strip)

    for total_failed in soup.find_all("span", class_="failed"):
        total_failed_strip = total_failed.text.strip()
        print(total_failed_strip)

    total_errors = soup.find_all("span", class_="error")
    print(total_errors[0].text)

    for total_xfailed in soup.find_all("span", class_="xfailed"):
        total_xfailed_strip = total_xfailed.text.strip()
        print(total_xfailed_strip)

    for total_xpassed in soup.find_all("span", class_="xpassed"):
        total_xpassed_strip = total_xpassed.text.strip()
        print(total_xpassed_strip)

    b = BeautifulSoup(html, 'lxml')
    for result in b.find_all("tbody", class_="failed results-table-row"):
        #print(result)
        #tbody = result.find_all("tbody", class_="failed results-table-row")
        #print(tbody)
        val0 = result.find("td", class_="col-name").text
        list_val0 = []
        list_val0.append(result.find("td", class_="col-name").text)
        list_val1 = []
        list_val1.append(result.find("td", class_="col-result").text)
        val1 = result.find("td", class_="col-result").text
        val2 = result.find("td", class_="col-duration").text
        val3 = result.find("span", class_="error").text
        print("------------ Start Test Case ------------ ")
        print(list_val0)
        print(list_val1)
        print(val2)
        print(val3)
        print("\n")

    for result in b.find_all("tbody", class_="error results-table-row"):
        #print(result)
        #tbody = result.find_all("tbody", class_="failed results-table-row")
        #print(tbody)
        val0 = result.find("td", class_="col-name").text
        val1 = result.find("td", class_="col-result").text
        val2 = result.find("td", class_="col-duration").text
        val3 = result.find("span", class_="error").text
        print("------------ Start Test Case ------------ ")
        print(val0)
        print(val1)
        print(val2)
        print(val3)
        print("\n")

    for result in b.find_all("tbody", class_="passed results-table-row"):
        #print(result)
        #tbody = result.find_all("tbody", class_="failed results-table-row")
        #print(tbody)
        val0 = result.find("td", class_="col-name").text
        val1 = result.find("td", class_="col-result").text
        val2 = result.find("td", class_="col-duration").text
        val3 = result.find("div", class_="log").text
        print("------------ Start Test Case ------------ ")
        print(val0)
        print(val1)
        print(val2)
        print(val3)
        print("\n")

