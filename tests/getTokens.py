import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utilities.env_config import get_env

import random

import requests
import json
from bs4 import BeautifulSoup
from urllib.request import urlopen
import http.client
import mimetypes

number = random.randrange(1000, 9999, 4)
print(number)
telemovel_number = "900000014" #+ str(number)
print(telemovel_number)
email_contact = get_env("ONBOARDING_EMAIL_ALTERNATE_PREFIX") + str(telemovel_number) + get_env("ONBOARDING_EMAIL_DOMAIN")
print(email_contact)


def getTokenCore():
    url = 'https://identity.examplebank.example/Core/connect/token'
    headers = {'Content-Type': 'application/x-www-form-urlencoded'}
    body = {'grant_type': 'client_credentials',
            'client_id': get_env("BANK_API_CLIENT_ID"),
            'client_secret': get_env("BANK_API_CLIENT_SECRET"),
            'scope': get_env("BANK_API_SCOPE")}
    r = requests.post(url, headers=headers, data=body)
    print("Status Code Token Core:", r.status_code)
    objeto = json.loads(r.content)
    #print("Token: " + objeto['access_token'])
    #print("Token type: " + objeto['token_type'])
    token_bearer = "Bearer " + objeto['access_token']
    return token_bearer


def getTokenEmail():
    token_email = ""
    URL = "https://verification.examplebank.example/EmailVerificationToken"
    with urlopen(URL) as html_doc:
        text_html = html_doc.read()
        # print(text_html)
        soup = BeautifulSoup(text_html, "html.parser")
        for token in soup.select("tr:nth-child(1) td:nth-child(2)"):
            token_email = token.text.strip()
            # print(token_email)
    return token_email


token_core = getTokenCore()
print("Token Core: "+token_core)
token_email = getTokenEmail()
print("Token Email: "+token_email)

def confirmEmail(token_core, token_email):
    url = "https://api-qa.examplebank.example/api/profile/users/email-confirmation"

    payload = "{\"email-validation-token\": \""+token_email+"\"}"
    #print(payload)
    headers = {
        'Authorization': token_core,
        'Ocp-Apim-Subscription-Key': get_env("BANK_API_SUBSCRIPTION_KEY"),
        'Content-Type': 'application/json',
        'Accept': 'application/json; version=1',
        'Ocp-Apim-Trace': 'true',
        'Accept-Language': 'pt-PT',
        'User-Agent': 'Mozilla/5.0'
    }
    #print(headers)
    response = requests.request("PUT", url, headers=headers, data=payload)
    #print(response.text.encode('utf8'))
    return response.status_code

status_confirm_email = confirmEmail(token_core, token_email)
print("Status confirm email: ",status_confirm_email)

def loginUser(token_core, telemovel_number):
    url = "https://api-qa.examplebank.example/api/profile/users/00351"+telemovel_number+"/oldsessions"
    #print(url)
    payload = "{\"password\": \"" + get_env("APP_TEST_PIN") + "\"}"
    #print(payload)
    headers = {
        'Ocp-Apim-Subscription-Key': get_env("BANK_API_SUBSCRIPTION_KEY"),
        'Ocp-Apim-Trace': 'true',
        'Content-Type': 'application/json',
        'Accept': 'application/json; version=1',
        'Accept-Language': 'pt-PT',
        'User-Agent': 'Mozilla/5.0',
        'Accept-Encoding': 'gzip, deflate, br',
        'Content-Length': '20',
        'Authorization': token_core
    }
    #print(headers)
    response = requests.request("POST", url, headers=headers, data=payload)
    print("Status code Login user: ", response.status_code)
    #print(response.text.encode('utf8'))
    objeto = json.loads(response.content)
    #print("Token: " + objeto['data']['results'][0]['authorization-token'])
    token_user = "Bearer " + objeto['data']['results'][0]['authorization-token']
    return token_user

#token_user = loginUser(token_core, telemovel_number)
#print("Token user: "+token_user)

def get_nif():
    nif_filter = ''
    url1 = "https://testdata.examplebank.example/nif/?i=2"
    with urlopen(url1) as html_doc1:
        text_html1 = html_doc1.read()
        #print(text_html1)
        soup1 = BeautifulSoup(text_html1, "html.parser")
        #print(soup1)
        for nifs in soup1.select("#nif"):
            nif_filter = nifs.text.strip()
            #print(nif_filter)
    return nif_filter

nif = get_nif()
print("NIF:", nif)


def get_cc():
    cc_filter = ''
    url1 = "https://testdata.examplebank.example/cc/"
    with urlopen(url1) as html_doc1:
        text_html1 = html_doc1.read()
        # print(text_html1)
        soup1 = BeautifulSoup(text_html1, "html.parser")
        for ccs in soup1.select("#cc"):
            cc_filter = ccs.text.strip()
            cc_split = cc_filter.replace(" ", "")
            print(cc_split)
    return cc_split

cc = get_cc()
print("CC: "+cc)


def get_process_id(telemovel_number, token_user):
    url = "https://api-qa.examplebank.example/api/profile/users/00351" + telemovel_number + "/identity-verification-ids"

    payload = "{\"identity-process-type\": \"IdentityCheck\"\n}"
    headers = {
        'Authorization': token_user,
        'Ocp-Apim-Subscription-Key': get_env("BANK_API_SUBSCRIPTION_KEY"),
        'Content-Type': 'application/json',
        'Accept': 'application/json; version=1',
        'Ocp-Apim-Trace': 'true',
        'Accept-Language': 'pt-PT',
        'User-Agent': 'Mozilla/5.0'
    }
    response = requests.request("POST", url, headers=headers, data=payload)
    print("Status code get process id",response.status_code)
    objeto = json.loads(response.content)
    process_id_user = objeto['data']['results'][0]['process-id']
    print("Process id: "+process_id_user)
    #print(response.text.encode('utf8'))
    return process_id_user


def id_new_agent_accepted(token_user, process_id_user, telemovel_number, nif, email_contact, cc):
    url = "https://api-qa.examplebank.example/api/webhooks/profile/identity-verification-processes"

    payload = "{\"identificationprocess\": {\"result\": \"AGENT_ACCEPTED\",\"companyid\": \"examplebank\",\"filename\": \"" + process_id_user + "\",\"agentname\": \"EXAMPLE_AGENT\",\"identificationtime\": \"2020-01-01T00:00:00+00:00\",\"id\": \"EXAMPLE-ID\",\"href\": \"/api/v1/examplebank/identifications/" + process_id_user + ".zip\",\"type\": \"APP\",\"transactionnumber\": \"" + process_id_user + "\"},\"customdata\": {\"custom3\": null,\"custom4\": null,\"custom1\": null,\"custom2\": null,\"custom5\": null,\"trackingid\": \"" + process_id_user + "\"},\"contactdata\": {\"mobilephone\": \"+351" + telemovel_number + "\",\"email\": \"" + email_contact + "\"},\"userdata\": {\"birthday\": {    \"status\": \"MATCH\",    \"value\": \"1990-01-01\"},\"firstname\": {    \"status\": \"CHANGE\",    \"value\": \"ALICE EXAMPLE\",    \"original\": \"ALICE\"},\"address\": {},\"nationality\": {    \"status\": \"MATCH\",    \"value\": \"PT\"},\"gender\": {    \"status\": \"MATCH\",    \"value\": \"MALE\"},\"identlanguage\": {    \"status\": \"MATCH\",    \"value\": \"pt\"},\"lastname\": {    \"status\": \"CHANGE\",    \"value\": \"EXAMPLE\",    \"original\": \"EXAMPLE\"}},\"identificationdocument\": {\"country\": {    \"status\": \"NEW\",    \"value\": \"PT\"},\"number\": {    \"status\": \"NEW\",    \"value\": \"" + cc + "\"},\"issuedby\": {    \"status\": \"NEW\",    \"value\": \"SEE IMAGE\"},\"type\": {    \"status\": \"NEW\",    \"value\": \"IDCARD\"},\"validuntil\": {    \"status\": \"NEW\",    \"value\": \"2030-01-01\"}},\"attachments\": {\"pdf\": \"" + process_id_user + ".pdf\",\"audiolog\": \"" + process_id_user + ".mp3\",\"xml\": \"" + process_id_user + ".xml\",\"videolog\": \"" + process_id_user + ".mp4\",\"idbackside\": \"" + process_id_user + "_idbackside.jpg\",\"idfrontside\": \"" + process_id_user + "_idfrontside.jpg\",\"userface\": \"" + process_id_user + "_userface.jpg\"},\"questions\": {\"portuguese_id_card\": {    \"value\": \"" + nif + "\"}}}"
    headers = {
        'Authorization': token_user,
        'Ocp-Apim-Trace': 'true',
        'Content-Type': 'application/json',
        'Accept': 'application/json; version=1',
        'Accept-Language': 'pt-PT',
        'User-Agent': 'Mozilla/5.0'
    }
    response = requests.request("POST", url, headers=headers, data=payload)
    #print(response.text.encode('utf8'))
    print("Status code agent accepted",response.status_code)
    return response.status_code

process_id_user = get_process_id(telemovel_number, token_user)
print("Process ID"+process_id_user)
status_identitycheck_accepted = id_new_agent_accepted(token_user, process_id_user, telemovel_number, nif, email_contact, cc)
print("Status IDENTITYCHECK Accepted: ",status_identitycheck_accepted)


'''Example Street 1
0000-000 Example City'''
