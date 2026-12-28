# -*- coding: utf-8 -*-
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import base64
from datetime import datetime
import json
import os
import platform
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

last_step = None


class Test_02_onboarding_foreign(BaseClass):

    #@pytest.mark.trylast
    #@pytest.mark.ios
    def test_02_onboarding_foreign(self):

        global last_step
        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)

        date_today = datetime.now()
        print("now =", date_today)
        dt_string_1 = date_today.strftime("%d/%m/%Y")
        date_new_format = dt_string_1[0:8]
        print("date new format =", date_new_format)

        delay = self.delay_global()
        print(delay)
        number = random.randrange(1000, 9999, 4)
        print(number)
        telemovel_number = "90000" + str(number)
        print(telemovel_number)
        email_contact = get_env("ONBOARDING_EMAIL_PREFIX") + str(number) + get_env("ONBOARDING_EMAIL_DOMAIN")
        print(email_contact)
        log.info(telemovel_number)
        log.info(email_contact)

        user_first_name = names.get_first_name()
        user_mid_name = names.get_last_name()
        user_first_mid = user_first_name + " " + user_mid_name
        user_last_name = names.get_last_name()
        user_full_name = user_first_name + " " + user_mid_name + " " + user_last_name
        print(user_full_name)
        log.info(user_full_name)

        #self.driver.start_recording_screen()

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
            last_step = 'as a user I try to do a input code to do login'
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()
            print(last_step)

        log.info("Try to navigate until login page")

        def banners():
            try:
                last_step = 'As a user I try to click in next button present in banner login '
                WebDriverWait(self.driver, delay).until(
                    EC.presence_of_element_located((By.ID, "com.example.mobilebank:id/btnNext")))
                self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
                self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
                time.sleep(1)
                self.driver.find_element_by_id("com.example.mobilebank:id/btnStart").click()
                print(last_step)
            except Exception as e:
                log.warning("Jump banners")
                print("Jump banners")
                log.error(last_step)

        banners()

        def input_number(telemovel_number):
            try:
                last_step = 'As a user I try to input phone number '
                log.info("Check title welcome is displayed")
                WebDriverWait(self.driver, delay).until(EC.presence_of_element_located(
                    (By.ID, "com.example.mobilebank:id/textTitle")))
                print(last_step)

                last_step = 'As a user I try to input phone number'
                txt_title_welcome = self.driver.find_element_by_id("com.example.mobilebank:id/textTitle").text
                log.info(txt_title_welcome)
                print(txt_title_welcome)
                txt_subtitle_welcome = self.driver.find_element_by_id("com.example.mobilebank:id/textSubtitle").text
                print(txt_subtitle_welcome)
                last_step += ' And check if the country is Portugal '
                txt_country = self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").text
                print(last_step)
                if txt_country != "PT +351":
                    last_step += ' In case of dont be Portugal, I need to change the country '
                    self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").click()
                    WebDriverWait(self.driver, delay).until(
                        EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/search_src_text')))
                    self.driver.find_element_by_id('com.example.mobilebank:id/search_src_text').send_keys('Portugal')
                    time.sleep(2)
                    self.driver.find_element_by_xpath("//android.widget.TextView[@text='Portugal']").click()
                    print(last_step)
                self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextPhoneNumber").send_keys(telemovel_number)
                last_step += ' And insert the phone number ' + telemovel_number
                print(last_step)
                last_step += ' And try to go forwards'
                WebDriverWait(self.driver, delay).until(
                    EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext')))
                self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
                print(last_step)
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
                soup = BeautifulSoup(text_html, "html.parser")
                for sms in soup.select("tr:nth-child(1) td:nth-child(2)"):
                    code = sms.text.strip()
                for number_code in soup.select("tr:nth-child(1) td:nth-child(1)"):
                    number_sms = number_code.text.strip()
            return code, number_sms

        def input_sms_code(telemovel_number):
            try:
                last_step = 'As a user i would to receive the sms code and check if its correct '
                WebDriverWait(self.driver, delay).until(
                    EC.presence_of_element_located((By.XPATH, '//android.widget.TextView[@text="VERIFICAR N.º"]')))
                txt_title_sms = self.driver.find_element_by_id("com.example.mobilebank:id/title").text
                print(txt_title_sms)
                txt_subtitle_sms = self.driver.find_element_by_id("com.example.mobilebank:id/message").text
                print(txt_subtitle_sms)
                time.sleep(3)
                code = get_sms()
                print(code[0])
                print(code[1])
                if code[1] != '00351' + telemovel_number:
                    print("Entrou no IF check SMS code is correct")
                    time.sleep(10)
                    code = get_sms()
                WebDriverWait(self.driver, delay).until(
                    EC.element_to_be_clickable((By.CLASS_NAME, 'android.widget.EditText')))
                time.sleep(10)
                self.driver.find_element_by_class_name("android.widget.EditText").send_keys(code[0])
                time.sleep(3)
                print(last_step)
            except NoSuchElementException as e:
                log.warning("Jump input SMS code")
                log.error(last_step)

        input_sms_code(telemovel_number)

        try:
            WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/error")))
            btn_resend = self.driver.find_element_by_id("com.example.mobilebank:id/btnResend").click()
            time.sleep(3)
            code = get_sms()
            self.driver.find_element_by_class_name("android.widget.EditText").send_keys(code)
        except Exception as e:
            log.warning("SMS code is correct")

        def check_sms_code_is_invalid():
            try:
                last_step = 'As a user i can check is display alert code is wrong \n'
                WebDriverWait(self.driver, 3).until(
                    EC.visibility_of_element_located(
                        (By.ID, "O código de verificação é inválido.")))
                last_step = 'And click resend SMS code \n'
                self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Reenviar código"]').click()
                time.sleep(3)
                code = get_sms()
                last_step = 'And input new SMS code in field \n'
                self.driver.find_element_by_xpath('//*[@type="XCUIElementTypeTextField"]').send_keys(code)
            except Exception as e:
                log.info("SMS code is correct")
                print("Jump SMS code error")
                log.error(last_step)

        check_sms_code_is_invalid()

        def check_user_was_account():
            try:
                last_step = 'And check is display insert code title \n'
                return_ok = self.driver.find_element_by_id('com.example.mobilebank:id/forgotContainer').is_displayed()
                return return_ok
            except Exception as e:
                return False
                log.error(last_step)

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
            last_step = ' As a user i would to define a passcode '
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="DEFINE UM CÓDIGO"]')))
            txt_title_def_code = self.driver.find_element_by_id('com.example.mobilebank:id/title').text
            print(txt_title_def_code)
            log.info(txt_title_def_code)
            txt_subtitle_def_code = self.driver.find_element_by_id('com.example.mobilebank:id/message').text
            log.info(txt_subtitle_def_code)
            self.driver.find_element_by_class_name('android.widget.ImageButton').is_displayed()
            self.driver.find_element_by_class_name('android.view.View').is_displayed()

            input_code()
            print(last_step)
            last_step = 'and confirm the passcode'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="CONFIRMA O CÓDIGO"]')))
            txt_title_confirm_device = self.driver.find_element_by_id('com.example.mobilebank:id/title').text
            print(txt_title_confirm_device)
            log.info(txt_title_confirm_device)
            txt_subtitle_confirm_code = self.driver.find_element_by_id('com.example.mobilebank:id/message').text
            log.info(txt_subtitle_confirm_code)
            input_code()

            time.sleep(5)
            print(last_step)
        except Exception as e:
            print(e)
            log.warning("Jump input code")
            print("Jump input code")
            log.error(last_step)

        try:
            time.sleep(5)
            last_step = 'as a user a need to insert an email'
            WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="INSERE O TEU E-MAIL"]')))
            txt_title_input_email = self.driver.find_element_by_id('com.example.mobilebank:id/title').text
            print(txt_title_input_email)
            log.info(txt_title_input_email)
            txt_subtitle_input_email = self.driver.find_element_by_id('com.example.mobilebank:id/message').text
            log.info(txt_subtitle_input_email)
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextEmail').click()
            time.sleep(3)
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextEmail').send_keys(email_contact)
            print(last_step)
        except NoSuchElementException as e:
            print(e)
            raise Exception('Unverified email ')
            log.error("Unverified email ")
            log.error(last_step)

        time.sleep(3)

        try:
            log.info('Accept privacy politics')
            last_step = 'and accept privacy politics'
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable(
                    (By.ID, 'com.example.mobilebank:id/activeSwitch')))
            self.driver.find_element_by_id('com.example.mobilebank:id/activeSwitch').click()
            print(last_step)
            time.sleep(5)
            '''WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located
                                                    ((By.ID, 'com.example.mobilebank:id/pdfView')))
            time.sleep(3)
            scroll = TouchAction(self.driver)
            while True:
                scroll.long_press(x=525, y=1545).move_to(x=525, y=400).release().perform()
                enabled = self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').get_attribute('enabled')
                if enabled == 'true':
                    break
            self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').click()'''
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable
                                                    ((By.ID, 'com.example.mobilebank:id/btnNext')))
            last_step = 'and try to go forward'
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
            print(last_step)
        except NoSuchElementException as e:
            print(e)
            raise Exception('Not able to accept privacy ')
            log.error("Not able to accept privacy")
            log.error(last_step)

        try:
            last_step = 'and confirm email'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/title')))
            txt_title_verify_email = self.driver.find_element_by_id('com.example.mobilebank:id/title').text
            print(txt_title_verify_email)
            txt_subtitle_verify_email = self.driver.find_element_by_id('com.example.mobilebank:id/message').text
            print(txt_subtitle_verify_email)
            print(last_step)
        except NoSuchElementException as e:
            print(e)
            log.warning("Check verify email screen")
            print("Check verify email screen")
            log.error(last_step)

        time.sleep(3)

        def getTokenCore():
            url = 'https://identity.examplebank.example/Core/connect/token'
            headers = {'Content-Type': 'application/x-www-form-urlencoded'}
            body = {'grant_type': 'client_credentials', 'client_id': get_env("BANK_API_CLIENT_ID"),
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
                for number_code in soup.select("tr:nth-child(1) td:nth-child(1)"):
                    number_sms = number_code.text.strip()
            return token_email, number_sms

        token_core = getTokenCore()
        token_email = getTokenEmail()
        print(token_email[0])
        print(token_email[1])
        if token_email[1] != '00351' + telemovel_number:
            print("Entrou no IF check SMS code is correct")
            time.sleep(10)
            token_email = getTokenEmail()

        def confirmEmail(token_core, token_email):
            url = "https://api-qa.examplebank.example/api/profile/users/email-confirmation"

            payload = "{\"email-validation-token\": \"" + token_email[0] + "\"}"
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
            response = requests.request("PUT", url, headers=headers, data=payload)
            return response.status_code
        status_confirm_email = confirmEmail(token_core, token_email)
        print("Status code confirm email: " + str(status_confirm_email))

        try:
            last_step = 'and confirm register'
            WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text="REGISTO COMPLETO"]')))
            txt_title_register_email = self.driver.find_element_by_id('com.example.mobilebank:id/title').text
            print(txt_title_register_email)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnOK').is_displayed()
            self.driver.find_element_by_id('com.example.mobilebank:id/btnOK').click()
            print(last_step)
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump check register complete screen")
            print("Jump check register complete screen")
            log.error(last_step)

        try:
            last_step = 'and share localization'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="MELHORA A TUA EXPERIÊNCIA DIGITALBANK!"]')))
            txt_tite_share_location = self.driver.find_element_by_id('com.example.mobilebank:id/title').text
            print(txt_tite_share_location)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnRequestLocation').is_displayed()
            self.driver.find_element_by_id('com.example.mobilebank:id/btnSkipRequest').is_displayed()
            self.driver.find_element_by_id('com.example.mobilebank:id/btnSkipRequest').click()
            print(last_step)
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump check share localization screen")
            print("Jump check share localization screen")
            log.error(last_step)

        try:
            last_step = 'and try to start videocall'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="A tua conta digitalbank!"]')))
            txt_tite_your_account = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="A tua conta digitalbank!"]').text
            print(txt_tite_your_account)
            txt_subtite_your_account = self.driver.find_element_by_id('com.example.mobilebank:id/messageTextView').text
            print(txt_subtite_your_account)
            touch = TouchAction(self.driver)
            # print(self.driver.get_display_density())
            print(self.driver.get_window_size())
            touch.press(x=503, y=1517).move_to(x=495, y=244).release().perform()
            time.sleep(2)
            self.driver.find_element_by_xpath('//android.widget.TextView[@text="VideoChamada"]').is_displayed()
            self.driver.find_element_by_xpath('//android.widget.TextView[@text="VideoChamada"]').click()
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable(
                    (By.ID, 'com.example.mobilebank:id/btnStart')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnStart').click()
            print(last_step)
        except NoSuchElementException as e:
            print(e)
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
                    print(cc_replace)
            return cc_replace

        try:
            last_step = 'And insert personal information'
            WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="OS TEUS DADOS"]')))
            txt_title_your_data = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="OS TEUS DADOS"]').text
            print(txt_title_your_data)
            txt_subtitle_your_data = self.driver.find_element_by_id('com.example.mobilebank:id/subTitle').text
            print(txt_subtitle_your_data)
            print(last_step)
            last_step = 'and insert full name'
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextFullname').click()
            time.sleep(2)
            self.driver.find_element_by_id(
                'com.example.mobilebank:id/inputEditTextFullname').send_keys(user_full_name)
            print(last_step)
            nif = get_nif()
            log.info(nif)
            print(nif)
            last_step = 'and insert tax number'
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextTaxNumber').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextTaxNumber').send_keys(nif)
            print(last_step)
            time.sleep(3)
            last_step = 'and insert birthday date'
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextBirthDate').click()

            time.sleep(3)
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/mtrl_picker_header_toggle')))
            self.driver.find_element_by_id('com.example.mobilebank:id/mtrl_picker_header_toggle').click()

            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.CLASS_NAME, 'android.widget.EditText')))
            field_date = self.driver.find_element_by_class_name('android.widget.EditText')
            print(field_date)
            field_date.clear()
            field_date.send_keys("01/01/90")

            self.driver.back()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/confirm_button')))
            self.driver.find_element_by_id('com.example.mobilebank:id/confirm_button').click()
            print(last_step)
            last_step = 'and select gender'
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/inputEditTextGender')))
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextGender').click()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.XPATH, '//android.widget.TextView[@text="Masculino"]')))
            self.driver.find_element_by_xpath('//android.widget.TextView[@text="Masculino"]').click()
            print(last_step)

            last_step = 'and try to go forward'
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnConfirm')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnConfirm').click()
            print(last_step)
            time.sleep(5)
        except NoSuchElementException as e:
            print(e)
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
            print("Status code login user:", response.status_code)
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
            print("Status code get process id",response.status_code)
            objeto = json.loads(response.content)
            process_id_user = objeto['data']['results'][0]['process-id']
            print("Process id: "+process_id_user)
            #print(response.text.encode('utf8'))
            return process_id_user

        def id_new_agent_accepted(token_user, process_id_user, telemovel_number, nif, email_contact, cc):
            url = "https://api-qa.examplebank.example/api/webhooks/profile/identity-verification-processes"

            payload = "{\"identificationprocess\": {\"result\": \"AGENT_ACCEPTED\",\"companyid\": \"examplebank\",\"filename\": \""+process_id_user+"\",\"agentname\": \"EXAMPLE_AGENT\",\"identificationtime\": \"2020-01-01T00:00:00+00:00\",\"id\": \"EXAMPLE-ID\",\"href\": \"/api/v1/examplebank/identifications/"+process_id_user+".zip\",\"type\": \"APP\",\"transactionnumber\": \""+process_id_user+"\"},\"customdata\": {\"custom3\": null,\"custom4\": null,\"custom1\": null,\"custom2\": null,\"custom5\": null,\"trackingid\": \""+process_id_user+"\"},\"contactdata\": {\"mobilephone\": \"+351"+telemovel_number+"\",\"email\": \""+email_contact+"\"},\"userdata\": {\"birthday\": {    \"status\": \"MATCH\",    \"value\": \"1990-01-01\"},\"firstname\": {    \"status\": \"CHANGE\",    \"value\": \""+user_first_mid+"\",    \"original\": \""+user_first_name+"\"},\"address\": {},\"nationality\": {    \"status\": \"MATCH\",    \"value\": \"PT\"},\"gender\": {    \"status\": \"MATCH\",    \"value\": \"MALE\"},\"identlanguage\": {    \"status\": \"MATCH\",    \"value\": \"pt\"},\"lastname\": {    \"status\": \"CHANGE\",    \"value\": \""+user_last_name+"\",    \"original\": \""+user_last_name+"\"}},\"identificationdocument\": {\"country\": {    \"status\": \"NEW\",    \"value\": \"PT\"},\"number\": {    \"status\": \"NEW\",    \"value\": \""+cc+"\"},\"issuedby\": {    \"status\": \"NEW\",    \"value\": \"SEE IMAGE\"},\"type\": {    \"status\": \"NEW\",    \"value\": \"IDCARD\"},\"validuntil\": {    \"status\": \"NEW\",    \"value\": \"2030-01-01\"}},\"attachments\": {\"pdf\": \""+process_id_user+".pdf\",\"audiolog\": \""+process_id_user+".mp3\",\"xml\": \""+process_id_user+".xml\",\"videolog\": \""+process_id_user+".mp4\",\"idbackside\": \""+process_id_user+"_idbackside.jpg\",\"idfrontside\": \""+process_id_user+"_idfrontside.jpg\",\"userface\": \""+process_id_user+"_userface.jpg\"},\"questions\": {\"portuguese_id_card\": {\"value\": \""+nif+"\"}}}"
            headers = {
                'Authorization': token_user,
                'Ocp-Apim-Trace': 'true',
                'Content-Type': 'application/json',
                'Accept': 'application/json; version=1',
                'Accept-Language': 'pt-PT',
                'User-Agent': 'Mozilla/5.0'
            }
            response = requests.request("POST", url, headers=headers, data=payload)
            # print(response.text.encode('utf8'))
            print("Status code agent accepted:", response.status_code)
            return response.status_code

        def id_new_agent_success(token_user, process_id_user, telemovel_number, nif, email_contact, cc):
            url = "https://api-qa.examplebank.example/api/webhooks/profile/identity-verification-processes"

            payload = "{\"identificationprocess\": {\"result\": \"SUCCESS\",\"companyid\": \"examplebank\",\"filename\": \""+process_id_user+"\",\"agentname\": \"EXAMPLE_AGENT\",\"identificationtime\": \"2020-01-01T00:00:00+00:00\",\"id\": \"EXAMPLE-ID\",\"href\": \"/api/v1/examplebank/identifications/"+process_id_user+".zip\",\"type\": \"APP\",\"transactionnumber\": \""+process_id_user+"\"},\"customdata\": {\"custom3\": null,\"custom4\": null,\"custom1\": null,\"custom2\": null,\"custom5\": null,\"trackingid\": \""+process_id_user+"\"},\"contactdata\": {\"mobilephone\": \"+351"+telemovel_number+"\",\"email\": \""+email_contact+"\"},\"userdata\": {\"birthday\": {    \"status\": \"MATCH\",    \"value\": \"1990-01-01\"},\"firstname\": {    \"status\": \"CHANGE\",    \"value\": \""+user_first_mid+"\",    \"original\": \""+user_first_name+"\"},\"address\": {},\"nationality\": {    \"status\": \"MATCH\",    \"value\": \"PT\"},\"gender\": {    \"status\": \"MATCH\",    \"value\": \"MALE\"},\"identlanguage\": {    \"status\": \"MATCH\",    \"value\": \"pt\"},\"lastname\": {    \"status\": \"CHANGE\",    \"value\": \""+user_last_name+"\",    \"original\": \""+user_last_name+"\"}},\"identificationdocument\": {\"country\": {    \"status\": \"NEW\",    \"value\": \"PT\"},\"number\": {    \"status\": \"NEW\",    \"value\": \""+cc+"\"},\"issuedby\": {    \"status\": \"NEW\",    \"value\": \"SEE IMAGE\"},\"type\": {    \"status\": \"NEW\",    \"value\": \"IDCARD\"},\"validuntil\": {    \"status\": \"NEW\",    \"value\": \"2030-01-01\"}},\"attachments\": {\"pdf\": \""+process_id_user+".pdf\",\"audiolog\": \""+process_id_user+".mp3\",\"xml\": \""+process_id_user+".xml\",\"videolog\": \""+process_id_user+".mp4\",\"idbackside\": \""+process_id_user+"_idbackside.jpg\",\"idfrontside\": \""+process_id_user+"_idfrontside.jpg\",\"userface\": \""+process_id_user+"_userface.jpg\"},\"questions\": {\"portuguese_id_card\": {\"value\": \""+nif+"\"}}}"
            headers = {
                'Authorization': token_user,
                'Ocp-Apim-Trace': 'true',
                'Content-Type': 'application/json',
                'Accept': 'application/json; version=1',
                'Accept-Language': 'pt-PT',
                'User-Agent': 'Mozilla/5.0'
            }
            response = requests.request("POST", url, headers=headers, data=payload)
            # print(response.text.encode('utf8'))
            print("Status code agent success:", response.status_code)
            return response.status_code

        try:
            last_step = 'and try to start api services'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="DIZ OLÁ"]')))
            txt_title_say_hello = self.driver.find_element_by_xpath('//android.widget.TextView[@text="DIZ OLÁ"]').text
            print(txt_title_say_hello)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnStart').click()
            time.sleep(10)
            print(last_step)
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump say hello screen")
            print("Jump say hello screen")
            log.error(last_step)

        self.driver.close_app()

        token_core = getTokenCore()
        token_user = loginUser(token_core, telemovel_number)
        process_id_user = get_process_id(telemovel_number, token_user)
        #print(process_id_user)
        cc = get_cc()
        status_identitycheck_accepted = id_new_agent_accepted(token_user, process_id_user, telemovel_number, nif,
                                                       email_contact, cc)
        #print(status_identitycheck_accepted)

        status_id_success = id_new_agent_success(token_user, process_id_user, telemovel_number, nif,
                                                 email_contact, cc)
        #print(status_id_success)

        time.sleep(10)

        try:
            last_step = 'try to open app after videocall'
            log.info('Open App')
            self.driver.launch_app()
            time.sleep(3)
            print(last_step)
        except NoSuchElementException as e:
            e.msg('Not able launch app')
            log.error(last_step)

        try:
            last_step = 'Try to do login after videocall'
            log.info('Navegate to login')
            print(last_step)
            banners()
        except NoSuchElementException as e:
            e.msg('Not able to navegate to login')
            log.error(last_step)

        try:
            last_step = 'Try to insert number after login'
            log.info('Input number')
            input_number(telemovel_number)
            print(last_step)
        except NoSuchElementException as e:
            e.msg('Not able to get number')
            log.error(last_step)

        try:
            last_step = 'Receive sms code'
            log.info('Get sms code')
            input_sms_code(telemovel_number)
            print(last_step)
        except NoSuchElementException as e:
            e.msg('Not able to get sms code')
            log.error(last_step)

        try:
            time.sleep(2)
            WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/error")))
            btn_resend = self.driver.find_element_by_id("com.example.mobilebank:id/btnResend").click()
            time.sleep(3)
            code = get_sms()
            self.driver.find_element_by_class_name("android.widget.EditText").send_keys(code)
        except Exception as e:
            log.warning("SMS code is correct")

        def check_passcode_screen():
            try:
                log.info('code is displayed again')
                code_is_show = WebDriverWait(self.driver, 10).until(
                    EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/digit1')))
                if code_is_show.is_displayed():
                    time.sleep(5)
                    input_code()
                    time.sleep(3)
            except Exception as e:
                log.info('2nd time code is not displayed')
                log.error(last_step)

        check_passcode_screen()

        try:
            last_step = 'and try to continue'
            log.info('Option continue')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnContinue')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnContinue').click()
            print(last_step)
        except NoSuchElementException as e:
            e.msg('Option continue not displayed')
            log.error(last_step)

        check_passcode_screen()

        check_passcode_screen()

        try:
            last_step = 'and try to confirm personal information'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="INFORMAÇÃO RECOLHIDA"]')))
            txt_title_screen = self.driver.find_element_by_xpath('//android.widget.TextView[@text="INFORMAÇÃO RECOLHIDA"]').text
            print(txt_title_screen)
            print(last_step)
            last_step = 'and try to go forward'
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Jump check info collected")
            print("Jump check info collected")
            log.error(last_step)


        try:
            last_step = 'and try to select occupation'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="QUAL É A TUA OCUPAÇÃO?"]')))
            txt_title_screen = self.driver.find_element_by_xpath('//android.widget.TextView[@text="QUAL É A TUA OCUPAÇÃO?"]').text
            print(txt_title_screen)
            time.sleep(2)
            self.driver.find_element_by_id('com.example.mobilebank:id/radioBtn').click()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext')))
            last_step = 'and try to go forward'
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Jump check occupation")
            print("Jump check occupation")
            log.error(last_step)

        try:
            last_step = 'and try to confirm address'
            log.info('Set address')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="A MINHA MORADA"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="A MINHA MORADA"]').text
            print(txt_title_screen)
            print(last_step)
            last_step = 'and insert address'
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextAddressLine1').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextAddressLine1').send_keys("Example Street")
            self.driver.hide_keyboard()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextAddressLine2').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextAddressLine2').send_keys("1")
            self.driver.hide_keyboard()
            print(last_step)
            last_step = 'and insert Zip Code'
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextZipCode').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextZipCode').send_keys("0000-001")
            self.driver.hide_keyboard()
            print(last_step)
            last_step = 'and insert city'
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextCity').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextCity').send_keys("Example City")
            self.driver.hide_keyboard()
            print(last_step)
            last_step = 'and try to go forward'
            self.driver.find_element_by_id('com.example.mobilebank:id/activeSwitch').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
            print(last_step)
        except Exception as e:
            log.error("Jump check input address")
            print("Jump check input address")
            log.error(last_step)

        try:
            last_step = 'and inserti information about nationality'
            log.info('Personal information')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="DADOS PESSOAIS"]')))
            title_personal_info = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="DADOS PESSOAIS"]').text
            print(title_personal_info)
            print(last_step)
            last_step = 'and select a country'
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextCountry').click()
            time.sleep(1)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.ID, 'com.example.mobilebank:id/search_src_text')))
            self.driver.find_element_by_id('com.example.mobilebank:id/search_src_text').send_keys('Brasil')
            country = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.EditText[@text = "Brasil"]'))).text
            print(country)
            self.driver.find_element_by_xpath('//android.widget.TextView[@text = "Brasil"]').click()
            print(last_step)
            last_step = 'And try to go forward'
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
            print(last_step)
        except NoSuchElementException as e:
            e.msg('NOt able to set personal date')
            log.error(last_step)

        try:
            last_step = 'and try to select an ExampleBank place'
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH,
                     '//android.widget.TextView[@text="A tua conta digitalbank! vai ser aberta numa Caixa do ExampleBank."]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="A tua conta digitalbank! vai ser aberta numa Caixa do ExampleBank."]').text
            print(txt_title_screen)
            print(last_step)
            last_step = 'and try to go forward'
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnAccept')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Jump check select bank")
            print("Jump check select bank")
            log.error(last_step)

        try:
            log.info('OPtion General conditions')
            time.sleep(5)
            last_step = 'Try to accept general condition'
            WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="REGISTO DE CONSENTIMENTOS"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="DOCUMENTOS LEGAIS"]').text
            print(txt_title_screen)
            #time.sleep(15)
            listAccept = self.driver.find_elements_by_class_name('android.widget.Switch')
            listAccept[0].click()

            WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="Condições Gerais"]')))
            time.sleep(5)
            scroll = TouchAction(self.driver)

            while True:
                scroll.long_press(x=525, y=1545).move_to(x=525, y=400).release().perform()
                enabled = self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').get_attribute('enabled')
                if enabled == 'true':
                    break
            self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').click()
            print(last_step)
        except NoSuchElementException as e:
            e.msg('Not able to accept documents')
            log.error(last_step)

            time.sleep(2)

        try:
            log.info('Legally documents')
            last_step = 'Try to accept legally documents'
            WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="REGISTO DE CONSENTIMENTOS"]')))
            listAccept = self.driver.find_elements_by_class_name('android.widget.Switch')
            listAccept[1].click()
            time.sleep(20)

            scroll = TouchAction(self.driver)
            while True:
                scroll.long_press(x=530, y=1545).move_to(x=530, y=400).release().perform()
                enabled = self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').get_attribute('enabled')
                if enabled == 'true':
                    break
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnAccept')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Jump check accept consent")
            log.error(last_step)

        time.sleep(1)

        '''
        try:
            log.info('Option Privacy politics digitalbank')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="Política de Privacidade digitalbank!"]')))
            listAccept = self.driver.find_elements_by_class_name('android.widget.Switch')
            listAccept[2].click()
        except NoSuchElementException as e:
            log.error("Jump check accept consent")
            time.sleep(1)
        '''

        try:
            log.info('Consents')
            last_step = 'And try to accept all personality comunication'
            # optionPersonality = WebDriverWait(self.driver, delay).until(
            #    EC.visibility_of_element_located(
            #        (By.XPATH, '//android.widget.TextView[@text="Comunicações Personalizadas"]'))).text
            # print(optionPersonality)
            listAccept = self.driver.find_elements_by_class_name('android.widget.Switch')
            listAccept[2].click()
            time.sleep(2)
            listAccept = self.driver.find_elements_by_class_name('android.widget.Switch')
            listAccept[3].click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Jump check accept consent")
            log.error(last_step)

        try:
            last_step = 'And try to go forward after consents'
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Jump check accept consent")
            print("Jump check accept consent")
            log.error(last_step)

        try:
            last_step = 'and check account verification'
            WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="A TUA CONTA ESTÁ A SER VERIFICADA…"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="A TUA CONTA ESTÁ A SER VERIFICADA…"]').text
            print(txt_title_screen)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Jump check wait verify account")
            print("Jump check wait verify account")
            log.error(last_step)

        try:
            WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="CONTINUAMOS A VERIFICAR A TUA CONTA…"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="CONTINUAMOS A VERIFICAR A TUA CONTA…"]').text
            print(txt_title_screen)
        except Exception as e:
            log.warning("Jump check continue wait verify account")
            print("Jump check wait continue verify account")
            log.error(last_step)

        try:
            last_step = 'and wait for success'
            txt_title_screen = WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text= "CONGRATS, A TUA CONTA FOI VERIFICADA!"]'))).text
            print(txt_title_screen)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnOk').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Jump check congrats account created")
            print("Jump check congrats account created")
            log.error(last_step)

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        current_os = platform.system().lower()
        if current_os == 'windows':
            self.driver.save_screenshot(currentDirectory + "\\Reports\\" + ts + ".png")
        elif current_os == 'darwin':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")
        elif current_os == 'linux':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")