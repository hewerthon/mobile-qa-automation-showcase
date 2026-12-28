import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utilities.env_config import get_env

import requests
import json
import yagmail
import os
import zipfile

print('Beginning file download with requests')

url = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/distribution_groups/daily%20releases/releases/latest'
headers = {'X-API-Token': get_env("DISTRIBUTION_API_TOKEN")}
r = requests.get(url, headers=headers)
print(r.status_code)
objeto = json.loads(r.content)
print(objeto['download_url'])
print(objeto['version'])
print(objeto['id'])
print(objeto['short_version'])

receiver = [get_env("REPORT_RECEIVER_EMAIL"), get_env("REPORT_BCC_EMAIL")]
body = "Segue em anexo report build version "+objeto['short_version']
filename = "Reports.zip"
html = ''
img = ''

#oauth2_file="OAuth.json"
yag = yagmail.SMTP(get_env("YAGMAIL_SENDER_EMAIL"), get_env("SMTP_PASSWORD"))
yag.send(
    to=[receiver[0], receiver[1]],
    subject="Report Release Candidate",
    contents=[body, html, img],
    attachments=filename,
)