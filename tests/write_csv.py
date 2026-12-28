import os
import csv
from bs4 import BeautifulSoup
from itertools import zip_longest

currentDirectory = os.getcwd()
print(currentDirectory)

check_file = os.path.exists("/Reports/ios-report-settings-part2.html")
#if check_file:

with open(currentDirectory + "/Reports/ios-report-settings-part2.html", "r") as file:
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

b = BeautifulSoup(html, 'lxml')

data_failed = []

data_time_failed = []
data_failed_name = []
data_failed_result = []
data_failed_duration = []
data_failed_log = []
for result in b.find_all("tbody", class_="failed results-table-row"):
    val0 = result.find("td", class_="col-name").text
    val1 = result.find("td", class_="col-result").text
    val2 = result.find("td", class_="col-duration").text
    val3 = result.find("span", class_="error").text
    print("------------ Start Test Case ------------ ")
    data_time_failed.append(data_transform)
    data_failed.append(val0)
    data_failed_name.append(val0)
    data_failed.append(val1)
    data_failed_result.append(val1)
    data_failed.append(val2)
    data_failed_duration.append(val2)
    data_failed.append(val3)
    data_failed.append("\n")
    print(val0)
    print(val1)
    print(val2)
    print(val3)
    print("\n")
failed_log = str(data_failed)
print(failed_log)

d = [data_time_failed, data_failed_name, data_failed_result, data_failed_duration]
export_data = zip_longest(*d, fillvalue='')
with open(currentDirectory + '/Analytics/employee_file.csv', 'a', encoding="ISO-8859-1", newline='') as myfile:
      wr = csv.writer(myfile)
      wr.writerows(export_data)
myfile.close()


data_error = []
data_time_error = []
data_error_name = []
data_error_result = []
data_error_duration = []
data_error_log = []

for result in b.find_all("tbody", class_="error results-table-row"):

    val0 = result.find("td", class_="col-name").text
    val1 = result.find("td", class_="col-result").text
    val2 = result.find("td", class_="col-duration").text
    val3 = result.find("span", class_="error").text

    print("------------ Start Test Case ------------ ")
    data_time_error.append(data_transform)
    data_error.append(val0)
    data_error_name.append(val0)
    data_error.append(val1)
    data_error_result.append(val1)
    data_error.append(val2)
    data_error_duration.append(val2)
    data_error.append(val3)
    data_error.append("\n")

    print(val0)
    print(val1)
    print(val2)
    print(val3)
    print("\n")

d = [data_time_error, data_error_name, data_error_result, data_error_duration]
export_data = zip_longest(*d, fillvalue='')
with open(currentDirectory + '/Analytics/employee_file.csv', 'a', encoding="ISO-8859-1", newline='') as myfile:
      wr = csv.writer(myfile)
      wr.writerows(export_data)
myfile.close()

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
    print("------------ Start Test Case ------------ ")
    data_time_passed.append(data_transform)
    data_passed.append(val0)
    data_passed_name.append(val0)
    data_passed.append(val1)
    data_passed_result.append(val1)
    data_passed.append(val2)
    data_passed_duration.append(val2)

    print(val0)
    print(val1)
    print(val2)
    print(val3)
    print("\n")

d = [data_time_passed, data_passed_name, data_passed_result, data_passed_duration]
export_data = zip_longest(*d, fillvalue='')
with open(currentDirectory + '/Analytics/employee_file.csv', 'a', encoding="ISO-8859-1", newline='') as myfile:
      wr = csv.writer(myfile)
      wr.writerows(export_data)
myfile.close()




