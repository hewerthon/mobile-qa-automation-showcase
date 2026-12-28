import sys
import os
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[0]))
from utilities.env_config import get_env

import requests
import json

directory = os.environ.get("SHAREPOINT_UPLOAD_DIRECTORY", str(Path(__file__).resolve().parent / "tests" / "app"))
data = {'grant_type': "client_credentials",
        'resource': "https://graph.microsoft.com",
        'client_id': get_env("SHAREPOINT_CLIENT_ID"),
        'client_secret': get_env("SHAREPOINT_CLIENT_SECRET")}

URL = "https://login.microsoftonline.com/" + get_env("SHAREPOINT_TENANT_ID") + "/oauth2/v2.0/token"
r = requests.post(url=URL, data=data)
j = json.loads(r.text)
print("Get Token: " + str(r.status_code))
TOKEN = j["access_token"]

URL = "https://graph.microsoft.com/v1.0/users/" + get_env("SHAREPOINT_DRIVE_USER_ID") + "/drive/root:/IPA"
headers = {'Authorization': "Bearer " + TOKEN}
r = requests.get(URL, headers=headers)
j = json.loads(r.text)
print("Status Token: " + str(r.status_code))
print("Uploading file(s) to " + URL)

'''for root, dirs, files in os.walk(directory):
    for filename in files:
        filepath = os.path.join(root, filename)
        print("Uploading "+ filename + "....")
        fileHandle = open(filepath, 'rb')
        r = requests.put(URL+"/"+filename+":/content", data=fileHandle, headers=headers)
        print(r.status_code)
        fileHandle.close()
        if r.status_code == 200 or r.status_code == 201:
            #remove folder contents
            print("succeeded, removing original file...")
            os.remove(os.path.join(root, filename))'''
print("Script completed")
raise SystemExit
