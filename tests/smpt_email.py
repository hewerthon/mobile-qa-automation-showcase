import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utilities.env_config import get_env

import email, smtplib, ssl, csv
from dominate.tags import html_tag, html, div, body
from jinja2 import Template
from email import encoders
from email.headerregistry import Address
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import List
from itertools import zip_longest
import requests
import json
import os
import zipfile
import pandas as pd
from bs4 import BeautifulSoup
from lxml import etree


class RowTable:
    test = ''
    duration = ''
    result = ''
    log = ''
    last_step = ''


currentDirectory = os.getcwd()
print(currentDirectory)

with open(currentDirectory + "/apk_file.txt", "r") as file:
    apk_temp = file.read()
    apk_file = apk_temp.rstrip()
    print("\nAPK file")
    print(apk_file)

if apk_file == "app_qa_candidate_release.apk":
    url = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/distribution_groups/release%20candidate/releases/latest'
elif apk_file == "app_qa_daily_release.apk":
    url = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/distribution_groups/daily%20releases/releases/latest'
elif apk_file == "app_qa_${{ parameters.branch_execution_android }}_id_release.apk":
    url = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/releases/${{ parameters.run_by_id }}'

headers = {'X-API-Token': get_env("DISTRIBUTION_API_TOKEN")}
r = requests.get(url, headers=headers)
print("Status Code:",r.status_code)
objeto = json.loads(r.content)
print("URL: "+objeto['download_url'])
print("Build Number: "+objeto['version'])
print("ID Build:", objeto['id'])
print("Version Build: "+objeto['short_version'])

check_file = os.path.exists("/tests/Reports/android-report.html")
with open(currentDirectory + "/Reports/android-report.html", "r") as file:
    html = file.read()

# print(html)
soup = BeautifulSoup(html, "html.parser")

date_time = soup.select("body:nth-child(2) > p:nth-child(3)")
print(date_time[0].text)
get_date = date_time[0].text
date_formt = get_date[20:43]
transfor = date_formt.replace(" at ", "-")
data_transform = transfor.replace(":", "-")
print(data_transform)

total_test = soup.select("body:nth-child(2) > p:nth-child(7)")
total_test_strip = total_test[0].text
print(total_test_strip)

total_passed = soup.find_all("span", class_="passed")
total_passed_strip = total_passed[0].text
print(total_passed_strip)

total_failed = soup.find_all("span", class_="failed")
total_failed_strip = total_failed[0].text
print(total_failed_strip)

total_skipped = soup.find_all("span", class_="skipped")
total_skipped_strip = total_skipped[0].text
print(total_skipped_strip)

total_errors = soup.find_all("span", class_="error")
total_errors_strip = total_errors[0].text
print(total_errors_strip)

total_xfailed = soup.find_all("span", class_="xfailed")
total_xfailed_strip = total_xfailed[0].text
print(total_xfailed_strip)

total_xpassed = soup.find_all("span", class_="xpassed")
total_xpassed_strip = total_xpassed[0].text
print(total_xpassed_strip)

#text_last_step = soup.find_all("br", class_="31m[1mERROR")
#print(text_last_step)
#for row_text in text_last_step:
#    print(row_text.get_text())


def createRowsTable(statusReportList, passed):

    return_rows = ''
    color = '#088A29'
    if not passed:
        color = '#d5735e'
    for rowItem in statusReportList:
        return_rows = return_rows + """</tr>   
              <td style="border: solid black 1px; color:{}">{}</td>   
              <td style="border: solid black 1px; color:{}">{}</td>   
        	  <td style="border: solid black 1px; color:{}">{}</td>
        	  <td style="border: solid black 1px; color:{}">{}</td>
        	  <td style="border: solid black 1px; color:{}">{}</td>
            </tr>  """
        return_rows = return_rows.format(color, rowItem.result, color, rowItem.test, color, rowItem.duration, color, rowItem.error, color, rowItem.log)
    return return_rows


rows_table_email_success = []
rows_table_email_failed = []
rows_table_email_error = []

b = BeautifulSoup(html, 'lxml')

#list success result
data_passed = []
data_time_passed = []
data_passed_name = []
data_passed_result = []
data_passed_duration = []
data_passed_log = []

for result in b.find_all("tbody", class_="passed results-table-row"):
    val0 = result.find("td", class_="col-name").text
    val1 = result.find("td", class_="col-result").text
    val2 = result.find("td", class_="col-duration").text
    val3 = result.find("div", class_="log").text
    row = RowTable()
    row.test = val0
    row.result = val1
    row.duration = val2
    row.log = val3
    rows_table_email_success.append(row)
    print("------------ Start Test Case Passed ------------")
    data_time_passed.append(data_transform)
    data_passed.append(val0)
    data_passed_name.append(val0)
    data_passed.append(val1)
    data_passed_result.append(val1)
    data_passed.append(val2)
    data_passed_duration.append(val2)
    data_passed.append(val3)
    print(val0)
    print(val1)
    print(val2)
    print(val3)
    print("\n")

d = [data_time_passed, data_passed_name, data_passed_result, data_passed_duration]
export_data = zip_longest(*d, fillvalue='')
with open(currentDirectory + '/Analytics/results_file_android.csv', 'a', encoding="ISO-8859-1", newline='') as myfile:
    wr = csv.writer(myfile)
    wr.writerows(export_data)
myfile.close()

data_failed = []
data_time_failed = []
data_failed_name = []
data_failed_result = []
data_failed_duration = []
data_failed_log = []
data_failed_error = []
for result in b.find_all("tbody", class_="failed results-table-row"):
    val0 = result.find("td", class_="col-name").text
    val1 = result.find("td", class_="col-result").text
    val2 = result.find("td", class_="col-duration").text
    val3 = result.find("span", class_="error").text
    log1 = result.find("div", class_="log")
    val4 = log1.find_all("br")
    print(len(val4.contents))
    row = RowTable()
    row.test = val0
    row.result = val1
    row.duration = val2
    row.error = val3
    row.log = val4
    rows_table_email_failed.append(row)
    print(rows_table_email_failed)
    print("------------ Start Test Case Failed ------------ ")
    data_time_failed.append(data_transform)
    data_failed.append(val0)
    data_failed_name.append(val0)
    data_failed.append(val1)
    data_failed_result.append(val1)
    data_failed.append(val2)
    data_failed_duration.append(val2)
    data_failed.append(val3)
    data_failed.append(val4)
    data_failed.append("\n")
    print(val0)
    print(val1)
    print(val2)
    print(val3)
    #print(val4)
    print("\n")

d = [data_time_failed, data_failed_name, data_failed_result, data_failed_duration]
export_data = zip_longest(*d, fillvalue='')
with open(currentDirectory + '/Analytics/results_file_android.csv', 'a', encoding="ISO-8859-1", newline='') as myfile:
    wr = csv.writer(myfile)
    wr.writerows(export_data)
myfile.close()

data_error = []
data_time_error = []
data_error_name = []
data_error_result = []
data_error_duration = []
data_error_log = []
data_error_error = []

for result in b.find_all("tbody", class_="error results-table-row"):
    val0 = result.find("td", class_="col-name").text
    val1 = result.find("td", class_="col-result").text
    val2 = result.find("td", class_="col-duration").text
    val3 = result.find("span", class_="error").text
    log1 = result.find("div", class_="log")
    empty_tags = [tag for tag in soup.body.find_all() if len(tag.contents) == 0]

    print(len(val4.contents))
    row = RowTable()
    row.test = val0
    row.result = val1
    row.duration = val2
    row.log = val4
    row.error = val3
    rows_table_email_error.append(row)
    print("------------ Start Test Case Error ------------ ")
    data_time_error.append(data_transform)
    data_error.append(val0)
    data_error_name.append(val0)
    data_error.append(val1)
    data_error_result.append(val1)
    data_error.append(val2)
    data_error_duration.append(val2)
    data_error.append(val3)
    data_error.append(val4)
    data_error.append("\n")
    print(val0)
    print(val1)
    print(val2)
    print(val3)
    print("\n")
d = [data_time_error, data_error_name, data_error_result, data_error_duration]
export_data = zip_longest(*d, fillvalue='')
with open(currentDirectory + '/Analytics/results_file_android.csv', 'a', encoding="ISO-8859-1", newline='') as myfile:
    wr = csv.writer(myfile)
    wr.writerows(export_data)
myfile.close()

subject = "DigitalBank! Report ${{ parameters.name }} build " + objeto['short_version']

return_rows_other_error = createRowsTable(rows_table_email_error, False)
return_rows_other_failed = createRowsTable(rows_table_email_failed, False)
return_rows_other_success = createRowsTable(rows_table_email_success, True)

body = """<html>
<head>

</head>
<body> 
    Hi All,<br>
	Please find the automated test status report below.<br>
	<br>
	
<table style="width:400px; border: solid black 1px; margin-top:20px">  
	<tr><td style="border: solid black 1px;color:black">{}</td></tr>
	<tr><td style="border: solid black 1px;color:green">{}</td></tr>
	<tr><td style="border: solid black 1px;color:red">{}</td></tr> 
	<tr><td style="border: solid black 1px;color:red">{}</td></tr>
	<tr><td style="border: solid black 1px;color:orange">{}</td></tr>
 </table><br>
  	
<table style="width:100px; border: solid black 1px">  
    <tr>  
      <th style="border: solid black 1px;background-color: #92a8d1">Result</th>
      <th style="border: solid black 1p;background-color: #92a8d1">Test</th>
	  <th style="border: solid black 1px;background-color: #92a8d1">Duration</th>
	  <th style="border: solid black 1px;background-color: #92a8d1">Error</th>
	  <th style="border: solid black 1px;background-color: #92a8d1">Logs</th>    
    </tr>"""
body = body + return_rows_other_success + return_rows_other_failed + return_rows_other_error
body = body + """ </table> 
  
  </body>
  </html>  """
body = body.format(total_test_strip, total_passed_strip, total_failed_strip, total_errors_strip, total_skipped_strip)

sender_email = get_env("SMTP_SENDER_EMAIL")
receiver_email = get_env("REPORT_RECEIVER_EMAIL")
bcc_email = get_env("REPORT_BCC_EMAIL")
password = get_env("SMTP_PASSWORD")

# Create a multipart message and set headers
message = MIMEMultipart()
message["From"] = "Test Automation MOBILEBANK <" + get_env("SMTP_SENDER_EMAIL") + ">"
message["To"] = receiver_email
message["Subject"] = subject
message["Bcc"] = bcc_email  # Recommended for mass emails

# Add body to email
message.attach(MIMEText(body, "html"))

'''for entry in os.scandir('.'):
    if entry.is_file():
        print(entry.name)'''

filename = currentDirectory + "/Reports-PyBot-Android.zip"  # In same directory as script

# Open ZIP file in binary mode
with open(filename, "rb") as attachment:
    # Add file as application/octet-stream
    # Email client can usually download this automatically as attachment
    part = MIMEBase("application", "octet-stream")
    part.set_payload(attachment.read())

# Encode file in ASCII characters to send by email
encoders.encode_base64(part)

# Add header as key/value pair to attachment part
part.add_header(
    "Content-Disposition",
    f"attachment; filename={'Reports-PyBot-Android.zip'}",
)

# Add attachment to message and convert message to string
print(message)
message.attach(part)

filename = currentDirectory + "/Analytics/results_file_android.csv"  # In same directory as script

# Open ZIP file in binary mode
with open(filename, "rb") as attachment:
    # Add file as application/octet-stream
    # Email client can usually download this automatically as attachment
    part1 = MIMEBase("application", "octet-stream")
    part1.set_payload(attachment.read())

# Encode file in ASCII characters to send by email
encoders.encode_base64(part1)

# Add header as key/value pair to attachment part
part1.add_header(
    "Content-Disposition",
    f"attachment; filename={'results_file_android.csv'}",
)

# Add attachment to message and convert message to string
message.attach(part1)
text = message.as_string()

try:
    smtpObj = smtplib.SMTP('smtp.example.com', 587)
except Exception as e:
    print(e)
    smtpObj = smtplib.SMTP_SSL('smtp.example.com', 465)
smtpObj.ehlo()
smtpObj.starttls()
smtpObj.login(sender_email, password)
for email in [item.strip() for item in get_env("REPORT_CONTACTS_EMAILS").split(",") if item.strip()]:
    smtpObj.sendmail(
        sender_email,
        email,
        text
    )

smtpObj.quit()
pass