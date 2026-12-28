# -*- coding: utf-8 -*-
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import base64
import json
import os
import random
import time
import pytest
import requests
import names
from appium import webdriver
from appium.webdriver.common.touch_action import TouchAction
from bs4 import BeautifulSoup
from urllib.request import urlopen
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.BaseClass_Reset import BaseClass


class Test_03_Onboarding_blacklist(BaseClass):

    # @pytest.mark.trylast
    def test_03_onboarding_blacklist(self):

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)

        delay = self.delay_global()
        print("Delay default", delay)

        number = 0
        telemovel_number = ''
        email_contact = ''
        user_first_name = names.get_first_name()
        user_mid_name = names.get_last_name()
        user_first_mid = user_first_name +" "+ user_mid_name
        user_last_name = names.get_last_name()
        user_full_name = user_first_name +" "+ user_mid_name +" "+ user_last_name
        print(user_full_name)
        log.info(user_full_name)

        # self.driver.start_recording_screen()

        def get_random_number():
            number = random.randrange(1000, 9999, 4)
            print(number)
            return number

        def get_telemovel_number(number):

            telemovel_number = "90000" + str(number)
            print(telemovel_number)
            log.info(telemovel_number)
            return telemovel_number

        def get_email_contact(number):
            email_contact = get_env("ONBOARDING_EMAIL_PREFIX") + str(number) + get_env("ONBOARDING_EMAIL_DOMAIN")
            print(email_contact)
            log.info(email_contact)
            return email_contact

        def input_code():
            last_step = 'As a user I try to do a input code to do login'
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="' + pin_digit + '"]').click()

        def advance_screen():
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'Próximo')))
            self.driver.find_element_by_accessibility_id('Próximo').click()

        log.info("Check button Próximo é apresentado")

        def banners():
            try:
                last_step = 'As a user I try to click in next button present in banner login \n'
                WebDriverWait(self.driver, delay).until(
                    EC.presence_of_element_located((By.XPATH, "//XCUIElementTypeStaticText[@name='Próximo']")))
                self.driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Próximo']").click()
                self.driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Próximo']").click()
                time.sleep(1)
                last_step += 'And click to start'
                self.driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Iniciar']").click()
            except Exception as e:
                log.warning("Jump banners")
                print("Jump banners")
                log.error(last_step)

        banners()
        number = get_random_number()
        telemovel_number = get_telemovel_number(number)
        email_contact = get_email_contact(number)

        def input_number(telemovel_number):
            try:
                last_step = 'As a user I try to input phone number \n'
                log.info("Check title Bem vindo é apresentado")
                WebDriverWait(self.driver, delay).until(
                    EC.presence_of_element_located((By.XPATH, "//*[@type='XCUIElementTypeTextField']")))
                phone = self.driver.find_elements_by_xpath("//*[@type='XCUIElementTypeTextField']")
                # print(phone)
                last_step += "And tap on input number telemovel \n"
                phone[1].click()
                last_step += "And input telemovel number random " + telemovel_number + "\n"
                phone[1].send_keys(telemovel_number)
                WebDriverWait(self.driver, delay).until(
                    EC.element_to_be_clickable((By.ID, 'Avançar')))
                last_step += "And tap advance button \n"
                self.driver.find_element_by_accessibility_id('Avançar').click()
            except NoSuchElementException as e:
                log.warning("Jump input telemovel")
                print("Jump input telemovel")
                log.error(last_step)

        input_number(telemovel_number)

        def get_sms():
            code = ""
            URL = "https://verification.examplebank.example/Sms"
            with urlopen(URL) as html_doc:
                text_html = html_doc.read()
                # print(text_html)
                soup = BeautifulSoup(text_html, "html.parser")
                for sms in soup.select("tr:nth-child(1) td:nth-child(2)"):
                    code = sms.text.strip()
                    # print(code)
            return code

        def input_sms_code(telemovel_number):
            try:
                last_step = 'As a user i would to receive the sms code and check if its correct \n'
                WebDriverWait(self.driver, delay).until(
                    EC.presence_of_element_located((By.ID, 'VERIFICAR N.º')))
                txt_title_sms = self.driver.find_element_by_accessibility_id('VERIFICAR N.º').text
                print(txt_title_sms)

                WebDriverWait(self.driver, delay).until(
                    EC.element_to_be_clickable((By.XPATH, '//*[@type="XCUIElementTypeTextField"]')))
                # time.sleep(5)
                code = get_sms()
                last_step += 'And input SMS code in field \n'
                self.driver.find_element_by_xpath('//*[@type="XCUIElementTypeTextField"]').send_keys(code)
            except NoSuchElementException as e:
                log.warning("Jump input SMS code")
                print("Jump input SMS code")
                log.error(last_step)

        input_sms_code(telemovel_number)

        def check_sms_code_is_invalid():
            try:
                last_step = 'As a user i can check is display alert code is wrong \n'
                WebDriverWait(self.driver, 3).until(
                    EC.visibility_of_element_located(
                        (By.ID, "O código de verificação é inválido.")))
                last_step += 'And click resend SMS code \n'
                self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Reenviar código"]').click()
                time.sleep(3)
                code = get_sms()
                last_step += 'And input new SMS code in field \n'
                self.driver.find_element_by_xpath('//*[@type="XCUIElementTypeTextField"]').send_keys(code)
            except Exception as e:
                log.info("SMS code is correct")
                print("Jump SMS code error")
                log.error(last_step)

        check_sms_code_is_invalid()

        def check_user_was_account():
            try:
                last_step = 'And check is display insert code title \n'
                return_ok = self.driver.find_element_by_accessibility_id('INSERE O CÓDIGO').is_displayed()
                return return_ok
            except Exception as e:
                return False

        time.sleep(3)

        contact_user_exist = check_user_was_account()
        print("Check is contact exist: " + str(contact_user_exist))
        log.info("Check is contact exist: " + str(contact_user_exist))

        def check_user_was_account(contact_user_exist):

            if contact_user_exist:
                last_step = 'And case insert code title is show need generate new number \n'
                print("User was exist - Remove App and try again")
                log.info("User was exist - Remove App and try again")
                last_step += 'Insert code: Close App to clean data user of DigitalBank App  \n'
                self.driver.close_app()
                try:
                    last_step += 'And open App all data cleaner  \n'
                    log.info('Open App')
                    self.driver.launch_app()
                    time.sleep(3)
                    last_step += 'And get new data of user \n'
                    number = get_random_number()
                    telemovel_number = get_telemovel_number(number)
                    email_contact = get_email_contact(number)
                    last_step += 'And passed to banners \n'
                    banners()
                    last_step += 'And Input number \n'
                    input_number(telemovel_number)
                    last_step += 'And input SMS code \n'
                    input_sms_code(telemovel_number)
                    last_step += 'And check code is wrong \n'
                    check_sms_code_is_invalid()
                except NoSuchElementException as e:
                    e.msg('Not able launch app')

        check_user_was_account(contact_user_exist)

        try:
            last_step = 'As a user i need define passcode \n'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'DEFINE UM CÓDIGO')))
            txt_title_def_code = self.driver.find_element_by_accessibility_id('DEFINE UM CÓDIGO').text
            log.info(txt_title_def_code)
            print(txt_title_def_code)
            log.info(txt_title_def_code)
            txt_subtitle_def_code = self.driver.find_element_by_accessibility_id(
                'Este código de 4 dígitos será o teu código de acesso à app').text
            log.info(txt_subtitle_def_code)

            input_code()

            last_step += 'And confirm passcode \n'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'CONFIRMA O CÓDIGO')))
            txt_title_confirm_device = self.driver.find_element_by_accessibility_id('CONFIRMA O CÓDIGO').text
            print(txt_title_confirm_device)
            log.info(txt_title_confirm_device)
            txt_subtitle_confirm_code = self.driver.find_element_by_accessibility_id(
                'Por favor, repete o código de 4 dígitos').text
            log.info(txt_subtitle_confirm_code)

            input_code()
        except Exception as e:
            print(e)
            log.warning("Jump input code")
            print("Jump input code")
            log.error(last_step)

        try:
            last_step = 'As a user i need input email \n'
            WebDriverWait(self.driver, 40).until(EC.presence_of_element_located((By.ID, 'INSERE O TEU E-MAIL')))
            txt_title_input_email = self.driver.find_element_by_accessibility_id('INSERE O TEU E-MAIL').text
            log.info(txt_title_input_email)
            print(txt_title_input_email)
            self.driver.find_element_by_accessibility_id('Insere o teu e-mail').click()
            time.sleep(3)
            self.driver.find_element_by_accessibility_id('Insere o teu e-mail').send_keys(email_contact)

            '''Version 1.14.0'''
            #self.driver.find_element_by_accessibility_id('política de privacidade').click()
            last_step += 'And see document privacy policy \n'
            self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="0"]').click()

            time.sleep(5)

            last_step += 'And tap back to input email screen \n'
            btn_back = self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]')
            print(btn_back)
            btn_back[0].click()
            
            time.sleep(3)

            '''
            actions = TouchAction(self.driver)
            btn_toggle = self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="0"]')
            actions.tap(btn_toggle)
            actions.perform()
            '''

            last_step += 'And tap to accept privacy policy \n'
            self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="0"]').click()
            last_step += 'And advance to next screen \n'
            advance_screen()
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump input email")
            print("Jump input email")
            log.error(last_step)

        time.sleep(3)

        try:
            last_step = 'As a user i need check show message email was send \n'
            WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located((By.ID, 'VERIFICA O TEU E-MAIL')))
            txt_title_check_email = self.driver.find_element_by_accessibility_id('VERIFICA O TEU E-MAIL').text
            log.info(txt_title_check_email)
            print(txt_title_check_email)
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            log.warning("Check verify email screen")
            print("Check verify email screen")
            log.error(last_step)

        time.sleep(5)

        def getTokenCore():
            url = 'https://identity.examplebank.example/Core/connect/token'
            headers = {'Content-Type': 'application/x-www-form-urlencoded'}
            body = {'grant_type': 'client_credentials',
                    'client_id': get_env("BANK_API_CLIENT_ID"),
                    'client_secret': get_env("BANK_API_CLIENT_SECRET"),
                    'scope': get_env("BANK_API_SCOPE")}
            r = requests.post(url, headers=headers, data=body)
            print("Status code token core:", r.status_code)
            objeto = json.loads(r.content)
            token_bearer = objeto['token_type'] + " " + objeto['access_token']
            return token_bearer

        def getTokenEmail():
            token_email = ""
            URL = "https://verification.examplebank.example/EmailVerificationToken"
            with urlopen(URL) as html_doc:
                text_html = html_doc.read()
                soup = BeautifulSoup(text_html, "html.parser")
                for token in soup.select("tr:nth-child(1) td:nth-child(2)"):
                    token_email = token.text.strip()
            return token_email

        last_step += 'And get token core by API \n'
        token_core = getTokenCore()
        last_step += 'And confirm email by API \n'
        token_email = getTokenEmail()

        def confirmEmail(token_core, token_email):
            url = "https://api-qa.examplebank.example/api/profile/users/email-confirmation"

            payload = "{\"email-validation-token\": \"" + token_email + "\"}"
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
        print("Status code confirm email: "+str(status_confirm_email))

        try:
            last_step = 'As a user i would see success of confirmation email \n'
            WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located((By.ID, 'REGISTO COMPLETO')))
            txt_title_register_complete = self.driver.find_element_by_accessibility_id('REGISTO COMPLETO').text
            print(txt_title_register_complete)
            log.info(txt_title_register_complete)
            #self.driver.find_element_by_accessibility_id('NOTIFICAÇÕES?').is_displayed()
            #self.driver.find_element_by_accessibility_id(
            #    'Para uma melhor experiência, sugerimos que permitas o envio de notificações').is_displayed()
            #self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').is_displayed()
            #self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Talvez depois"]').is_displayed()
            last_step += 'And tap maybe late \n'
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Talvez depois"]').click()
            #self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            log.warning("Jump check register complete screen")
            print("Jump check register complete screen")
            log.error(last_step)

        try:
            last_step = 'As a user i would accept localization permission \n'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'MELHORA A TUA EXPERIÊNCIA DIGITALBANK!')))
            txt_title_share_location = self.driver.find_element_by_accessibility_id(
                'MELHORA A TUA EXPERIÊNCIA DIGITALBANK!').text
            log.info(txt_title_share_location)
            print(txt_title_share_location)
            #self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Partilha a tua localização connosco para evitar transacções indevidas com os teus cartões e para poderes receber promoções contextualizadas"]').is_displayed()
            #self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="icn info"]').is_displayed()
            #self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Partilhar localização"]').is_displayed()
            #self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Mais tarde"]').is_displayed()
            last_step += 'And tap maybe late \n'
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Mais tarde"]').click()
        except Exception as e:
            log.warning("Jump check share localization screen")
            print("Jump check share localization screen")
            log.error(last_step)

        try:
            last_step = 'As a user i should see your account digitalbank \n'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeStaticText[@name="A tua conta digitalbank!"]')))
            txt_title_share_location = self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="A tua conta digitalbank!"]').text
            log.info(txt_title_share_location)
            print(txt_title_share_location)
            last_step += 'And tap video call option \n'
            self.driver.find_element_by_accessibility_id('VideoChamada').click()
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeButton[@name="Começar"]')))
            last_step += 'And tap start \n'
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Começar"]').click()
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            log.warning("Jump check your account digitalbank screen")
            print("Jump check your account digitalbank screen")
            log.error(last_step)

        def get_nif():
            nif_filter = ''
            url1 = "https://testdata.examplebank.example/nif/?i=2"
            with urlopen(url1) as html_doc1:
                text_html1 = html_doc1.read()
                # print(text_html1)
                soup1 = BeautifulSoup(text_html1, "html.parser")
                for nifs in soup1.select("#nif"):
                    nif_filter = nifs.text.strip()
                    print("NIF: " + str(nif_filter))
                    log.info("NIF: " + str(nif_filter))
            return nif_filter

        def get_cc():
            cc_filter = ''
            url1 = "https://testdata.examplebank.example/cc/"
            with urlopen(url1) as html_doc1:
                text_html1 = html_doc1.read()
                # print(text_html1)
                soup1 = BeautifulSoup(text_html1, "html.parser")
                for ccs in soup1.select("#cc"):
                    cc_filter = ccs.text.strip()
                    cc_replace = cc_filter.replace(" ", "")
                    print("CC: " + cc_replace)
                    log.info("CC: " + cc_replace)
            return cc_replace

        try:
            last_step = 'As a user i should see your data screen \n'
            WebDriverWait(self.driver, 40).until(EC.visibility_of_element_located((By.ID, 'OS TEUS DADOS')))
            txt_title_your_data = self.driver.find_element_by_accessibility_id('OS TEUS DADOS').text
            log.info(txt_title_your_data)
            print(txt_title_your_data)
            self.driver.find_element_by_accessibility_id(
                'Para cidadãos portugueses e portadores de certificado de residência português').is_displayed()
            last_step += 'And tap name field \n'
            self.driver.find_element_by_accessibility_id('Nome completo').click()
            time.sleep(2)
            last_step += 'And input name \n'
            self.driver.find_element_by_accessibility_id(
                'Nome completo').send_keys(user_full_name)
            #nif = get_nif()
            last_step += 'And get in black list NIF \n'
            nif = '000000001'
            self.driver.find_element_by_accessibility_id('Nº. Identificação Fiscal').click()
            last_step += 'And input NIF \n'
            self.driver.find_element_by_accessibility_id('Nº. Identificação Fiscal').send_keys(nif)
            last_step += 'And tap birth field \n'
            self.driver.find_element_by_accessibility_id('Data de Nascimento').click()
            touch = TouchAction(self.driver)
            #print(self.driver.get_display_density())
            #print(self.driver.get_window_size())
            last_step += 'And do swipe in date componente \n'
            i = 0
            while i < 6:
                touch.press(x=300, y=850).move_to(x=300, y=700).release().perform()
                print(i)
                i = i + 1
                time.sleep(2)
            
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'Género')))
            last_step += 'And tap gender field \n'
            self.driver.find_element_by_accessibility_id('Género').click()
            time.sleep(2)
            last_step += 'And do swipe in date componente \n'
            touch.press(x=300, y=700).move_to(x=300, y=850).release().perform()
            time.sleep(2)
            last_step += 'And tap advance button \n'
            advance_screen()
            time.sleep(5)
            #self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Tens de ter pelo menos 18 anos!"]').text
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            log.warning("Jump input data account digitalbank screen")
            print("Jump input data account digitalbank screen")
            log.error(last_step)

        def loginUser(token_core, telemovel):
            url = "https://api-qa.examplebank.example/api/profile/users/00351" + telemovel + "/oldsessions"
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
            #print(response.text.encode('utf8'))
            objeto = json.loads(response.content)
            #print("Token: " + objeto['data']['results'][0]['authorization-token'])
            log.info("Status code login user: " + str(response.status_code))
            print("Status code login user: " + str(response.status_code))
            token_user = "Bearer " + objeto['data']['results'][0]['authorization-token']
            return token_user

        def get_process_id(telemovel_number, token_user):
            url = "https://api-qa.examplebank.example/api/profile/users/00351"+telemovel_number+"/identity-verification-ids"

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
            print("Status code get process id: " + str(response.status_code))
            log.info("Status code get process id: " + str(response.status_code))
            objeto = json.loads(response.content)
            process_id_user = objeto['data']['results'][0]['process-id']
            print("Process id: " + process_id_user)
            log.info("Process id: " + process_id_user)
            #print(response.text.encode('utf8'))
            return process_id_user

        def id_new_agent_accepted(token_user, process_id_user, telemovel_number, nif, email_contact, cc):
            url = "https://api-qa.examplebank.example/api/webhooks/profile/identity-verification-processes"

            payload = "{\"identificationprocess\": {\"result\": \"AGENT_ACCEPTED\",\"companyid\": \"examplebank\",\"filename\": \""+process_id_user+"\",\"agentname\": \"EXAMPLE_AGENT\",\"identificationtime\": \"2020-01-01T00:00:00+00:00\",\"id\": \"EXAMPLE-ID\",\"href\": \"/api/v1/examplebank/identifications/"+process_id_user+".zip\",\"type\": \"APP\",\"transactionnumber\": \""+process_id_user+"\"},\"customdata\": {\"custom3\": null,\"custom4\": null,\"custom1\": null,\"custom2\": null,\"custom5\": null,\"trackingid\": \""+process_id_user+"\"},\"contactdata\": {\"mobilephone\": \"+351"+telemovel_number+"\",\"email\": \""+email_contact+"\"},\"userdata\": {\"birthday\": {    \"status\": \"MATCH\",    \"value\": \"1990-01-01\"},\"firstname\": {    \"status\": \"CHANGE\",    \"value\": \""+user_first_mid+"\",    \"original\": \""+user_first_name+"\"},\"address\": {},\"nationality\": {    \"status\": \"MATCH\",    \"value\": \"PT\"},\"gender\": {    \"status\": \"MATCH\",    \"value\": \"MALE\"},\"identlanguage\": {    \"status\": \"MATCH\",    \"value\": \"pt\"},\"lastname\": {    \"status\": \"CHANGE\",    \"value\": \""+user_last_name+"\",    \"original\": \""+user_last_name+"\"}},\"identificationdocument\": {\"country\": {    \"status\": \"NEW\",    \"value\": \"PT\"},\"number\": {    \"status\": \"NEW\",    \"value\": \""+cc+"\"},\"issuedby\": {    \"status\": \"NEW\",    \"value\": \"SEE IMAGE\"},\"type\": {    \"status\": \"NEW\",    \"value\": \"IDCARD\"},\"validuntil\": {    \"status\": \"NEW\",    \"value\": \"2030-01-01\"}},\"attachments\": {\"pdf\": \""+process_id_user+".pdf\",\"audiolog\": \""+process_id_user+".mp3\",\"xml\": \""+process_id_user+".xml\",\"videolog\": \""+process_id_user+".mp4\",\"idbackside\": \""+process_id_user+"_idbackside.jpg\",\"idfrontside\": \""+process_id_user+"_idfrontside.jpg\",\"userface\": \""+process_id_user+"_userface.jpg\"},\"questions\": {\"portuguese_id_card\": {    \"value\": \""+nif+"\"}}}"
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
            log.info("Status code agent accepted: " + str(response.status_code))
            print("Status code agent accepted: " + str(response.status_code))
            return response.status_code

        def id_new_agent_success(token_user, process_id_user, telemovel_number, nif, email_contact, cc):
            url = "https://api-qa.examplebank.example/api/webhooks/profile/identity-verification-processes"

            payload = "{\"identificationprocess\": {\"result\": \"SUCCESS\",\"companyid\": \"examplebank\",\"filename\": \""+process_id_user+"\",\"agentname\": \"EXAMPLE_AGENT\",\"identificationtime\": \"2020-01-01T00:00:00+00:00\",\"id\": \"EXAMPLE-ID\",\"href\": \"/api/v1/examplebank/identifications/"+process_id_user+".zip\",\"type\": \"APP\",\"transactionnumber\": \""+process_id_user+"\"},\"customdata\": {\"custom3\": null,\"custom4\": null,\"custom1\": null,\"custom2\": null,\"custom5\": null,\"trackingid\": \""+process_id_user+"\"},\"contactdata\": {\"mobilephone\": \"+351"+telemovel_number+"\",\"email\": \""+email_contact+"\"},\"userdata\": {\"birthday\": {    \"status\": \"MATCH\",    \"value\": \"1990-01-01\"},\"firstname\": {    \"status\": \"CHANGE\",    \"value\": \""+user_first_mid+"\",    \"original\": \""+user_first_name+"\"},\"address\": {},\"nationality\": {    \"status\": \"MATCH\",    \"value\": \"PT\"},\"gender\": {    \"status\": \"MATCH\",    \"value\": \"MALE\"},\"identlanguage\": {    \"status\": \"MATCH\",    \"value\": \"pt\"},\"lastname\": {    \"status\": \"CHANGE\",    \"value\": \""+user_last_name+"\",    \"original\": \""+user_last_name+"\"}},\"identificationdocument\": {\"country\": {    \"status\": \"NEW\",    \"value\": \"PT\"},\"number\": {    \"status\": \"NEW\",    \"value\": \""+cc+"\"},\"issuedby\": {    \"status\": \"NEW\",    \"value\": \"SEE IMAGE\"},\"type\": {    \"status\": \"NEW\",    \"value\": \"IDCARD\"},\"validuntil\": {    \"status\": \"NEW\",    \"value\": \"2030-01-01\"}},\"attachments\": {\"pdf\": \""+process_id_user+".pdf\",\"audiolog\": \""+process_id_user+".mp3\",\"xml\": \""+process_id_user+".xml\",\"videolog\": \""+process_id_user+".mp4\",\"idbackside\": \""+process_id_user+"_idbackside.jpg\",\"idfrontside\": \""+process_id_user+"_idfrontside.jpg\",\"userface\": \""+process_id_user+"_userface.jpg\"},\"questions\": {\"portuguese_id_card\": {    \"value\": \""+nif+"\"}}}"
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
            log.info("Status code agent success: " + str(response.status_code))
            print("Status code agent success: " + str(response.status_code))
            return response.status_code

        try:
            last_step = 'As a user i should see say hello screen \n'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'DIZ OLÁ')))
            txt_title_say_hello = self.driver.find_element_by_accessibility_id('DIZ OLÁ').text
            print(txt_title_say_hello)
            last_step += 'And tap let go \n'
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="VAMOS A ISSO"]').click()
            time.sleep(5)
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            log.warning("Jump say hello screen")
            print("Jump say hello screen")
            log.error(last_step)

        try:
            last_step += 'And tap OK alert for first permission \n'
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeButton[@name="OK"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
        except Exception as e:
            log.info("Jump check first permission")
            print("Jump check first permission")
            log.error(last_step)

        try:
            last_step += 'And tap OK alert for second permission \n'
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeButton[@name="OK"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
        except Exception as e:
            log.info("Jump check permission camera")
            print("Jump check permission camera")
            log.error(last_step)

        try:
            last_step += 'And tap OK alert for third permission \n'
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeButton[@name="OK"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
        except Exception as e:
            log.info("Jump check permission microfone")
            print("Jump check permission microfone")
            log.error(last_step)

        time.sleep(2)
        last_step += 'And close App to start process IDENTITYCHECK \n'
        self.driver.close_app()

        last_step += 'And get token of site core \n'
        token_core = getTokenCore()
        time.sleep(2)
        last_step += 'And do login in API'
        token_user = loginUser(token_core, telemovel_number)
        time.sleep(2)
        last_step += 'And get process id of onboarding \n'
        process_id_user = get_process_id(telemovel_number, token_user)
        time.sleep(2)
        last_step += 'And get CC'
        cc = get_cc()
        last_step += 'And do accepted agent on IDENTITYCHECK \n'
        status_identitycheck_accepted = id_new_agent_accepted(token_user, process_id_user, telemovel_number, nif,
                                                       email_contact, cc)
        # self.driver.launch_app()

        time.sleep(5)
        last_step += 'And do success agent on IDENTITYCHECK \n'
        status_id_success = id_new_agent_success(token_user, process_id_user, telemovel_number, nif,
                                                 email_contact, cc)

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        self.driver.save_screenshot(currentDirectory + "/Reports/Onboarding_01_" + ts + ".png")

        try:
            last_step += 'And open App again \n'
            log.info('Open App')
            self.driver.launch_app()
            time.sleep(3)
        except NoSuchElementException as e:
            e.msg('Not able launch app')
            log.error(last_step)

        try:
            last_step += 'And call action banners \n'
            log.info('Navegate to login')
            banners()
        except NoSuchElementException as e:
            e.msg('Not able to navegate to login')
            log.error(last_step)

        try:
            last_step += 'And call action input number'
            log.info('Input number')
            input_number(telemovel_number)
        except NoSuchElementException as e:
            e.msg('Not able to get number')
            log.error(last_step)

        try:
            last_step += 'And call action get SMS code'
            log.info('Get sms code')
            input_sms_code(telemovel_number)
        except NoSuchElementException as e:
            e.msg('Not able to get sms code')
            log.error(last_step)

        try:
            last_step += 'And call action input passcode \n'
            log.info('Set passcode')
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'INSERE O CÓDIGO')))
            txt_title_def_code = self.driver.find_element_by_accessibility_id("INSERE O CÓDIGO").text
            print(txt_title_def_code)
            input_code()
            last_step += 'And call action Ok login new device \n'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'OK, continuar')))
            txt_title_new_device = self.driver.find_element_by_accessibility_id("OK, continuar").text
            print(txt_title_new_device)
            self.driver.find_element_by_accessibility_id('OK, continuar').click()
            log.info("Close alert login new device")
        except NoSuchElementException as e:
            e.msg('Passcode not displayed')
            log.error(last_step)

        try:
            last_step += 'And call action to accept notification \n'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'Allow')))
            self.driver.find_element_by_accessibility_id('Allow').click()
        except Exception as e:
            log.warning("Jump alert to allow notification")
            print("Jump Alert to allow notification")
            log.error(last_step)

        try:
            last_step = 'As a user i should see sorry screen \n'
            txtBlackList= WebDriverWait(self.driver, 30).until(
                EC.visibility_of_element_located((By.ID, 'Pedimos desculpa mas algo correu mal'))).text
            print(txtBlackList)
        except NoSuchElementException as e:
            e.msg('Not able to do blacklist')
            log.error(last_step)

        '''
        Video Recording 
            @start_recording_screen
            @stop_recording_screen
            @ Python convert to Base-64 in media(mp4 file
        '''

        '''
        video_record = self.driver.stop_recording_screen()
        ts_video = time.strftime("%Y_%m_%d_%H_%M_%S")
        #activity_video = self.driver.current_activity
        video_name = ts_video

        video_path = os.path.join(currentDirectory + "/", video_name + ".mp4")

        with open(video_path, "wb") as vd:
            vd.write(base64.b64decode(video_record))
        '''