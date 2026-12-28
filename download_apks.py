import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[0]))
from utilities.env_config import get_env

import requests
import json
import os
import platform

print('Beginning download daily file with requests')

#os.chdir('../')
current_os = platform.system().lower()
print(current_os)
currentDirectory: str = os.getcwd()
print(currentDirectory)
url_daily = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/distribution_groups/daily%20releases/releases/latest'
headers = {'X-API-Token': get_env("DISTRIBUTION_API_TOKEN")}
get_url_daily = requests.get(url_daily, headers=headers)
obj_daily = json.loads(get_url_daily.content)
print(obj_daily['download_url'])
print(obj_daily['version'])
print(obj_daily['id'])
print(obj_daily['short_version'])
get_file_daily = requests.get(obj_daily['download_url'])

if current_os == "darwin":
    apk_file_daily = currentDirectory + '/tests/app/app_qa_daily_release.apk'
    print(apk_file_daily)
elif current_os == "windows":
    apk_file_daily = currentDirectory + '\\tests\\app\\app_qa_daily_release.apk'
    print(apk_file_daily)
elif current_os == "linux":
    apk_file_daily = currentDirectory + '/tests/app/app_qa_daily_release.apk'
    print(apk_file_daily)

with open(apk_file_daily, 'wb') as f:
    f.write(get_file_daily.content)

# Retrieve HTTP meta-data
print(get_file_daily.status_code)


print('Beginning download candidate file with requests')

#url_candidate = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/distribution_groups/release%20candidate/releases/latest'
url_candidate = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/releases/1'
headers = {'X-API-Token': get_env("DISTRIBUTION_API_TOKEN")}
get_url_candidate = requests.get(url_candidate, headers=headers)
obj_candidate = json.loads(get_url_candidate.content)
print(obj_candidate['download_url'])
print(obj_candidate['version'])
print(obj_candidate['id'])
print(obj_candidate['short_version'])
get_file_candidate = requests.get(obj_candidate['download_url'])

if current_os == "darwin":
    apk_file_candidate = currentDirectory + '/tests/app/app_qa_candidate_release.apk'
    print(apk_file_candidate)
elif current_os == "windows":
    apk_file_candidate = currentDirectory + '\\tests\\app\\app_qa_candidate_release.apk'
    print(apk_file_candidate)
elif current_os == "linux":
    apk_file_candidate = currentDirectory + '/tests/app/app_qa_candidate_release.apk'
    print(apk_file_candidate)

with open(apk_file_candidate, 'wb') as f:
    f.write(get_file_candidate.content)

# Retrieve HTTP meta-data
print(get_file_candidate.status_code)


print('Beginning download candidate prod file with requests')

#url_candidate_prod = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/releases/1'
url_candidate_prod = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/releases/latest'

headers = {'X-API-Token': get_env("DISTRIBUTION_API_TOKEN")}
get_url_candidate_prod = requests.get(url_candidate_prod, headers=headers)
obj_candidate_prod = json.loads(get_url_candidate_prod.content)
print(obj_candidate_prod['download_url'])
print(obj_candidate_prod['version'])
print(obj_candidate_prod['id'])
print(obj_candidate_prod['short_version'])
get_file_candidate_prod = requests.get(obj_candidate_prod['download_url'])

if current_os == "darwin":
    apk_file_candidate_prod = currentDirectory + '/tests/app/app_qa_candidate_prod_release.apk'
    print(apk_file_candidate_prod)
elif current_os == "windows":
    apk_file_candidate_prod = currentDirectory + '\\tests\\app\\app_qa_candidate_prod_release.apk'
    print(apk_file_candidate_prod)
if current_os == "linux":
    apk_file_candidate_prod = currentDirectory + '/tests/app/app_qa_candidate_prod_release.apk'
    print(apk_file_candidate_prod)

with open(apk_file_candidate_prod, 'wb') as f:
    f.write(get_file_candidate_prod.content)

# Retrieve HTTP meta-data
print(get_file_candidate_prod.status_code)
