# -*- coding: utf-8 -*-
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import base64
import json
import os
import platform
import random
import time
import pytest
import requests
from appium import webdriver
from appium.webdriver.common.touch_action import TouchAction
from bs4 import BeautifulSoup
from urllib.request import urlopen
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.BaseClass import BaseClass


class Test_02_Onboarding(BaseClass):

    def test_02_onbording_2_after_call(self):

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)

        delay = self.delay_global()
        print(delay)
        #number = random.randrange(1000, 9999, 4)
        #print(number)
        #telemovel_number = "90000" + str(number)
        #print(telemovel_number)
        #email_contact = get_env("ONBOARDING_EMAIL_ALTERNATE_PREFIX") + str(number) + get_env("ONBOARDING_EMAIL_DOMAIN")
        #print(email_contact)
        #log.info(telemovel_number)

        #self.driver.start_recording_screen()


        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        log.info("Try to navigate until login page")

        def getTokenEmail():
            token_email = ""
            URL = "https://verification.examplebank.example/EmailVerificationToken"
            with urlopen(URL) as html_doc:
                text_html = html_doc.read()
                soup = BeautifulSoup(text_html, "html.parser")
                for token in soup.select("tr:nth-child(1) td:nth-child(1)"):
                    token_email = token.text.strip()
            return token_email

        token_email = getTokenEmail()
        print(token_email)
        self.driver.launch_app()
        WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/digit1')))
        input_code()
        time.sleep(3)

        def check_input_code():
            try:
                time.sleep(5)
                code_is_show = self.driver.find_element_by_id('com.example.mobilebank:id/digit1').is_displayed()
                return code_is_show
            except Exception as e:
                return False

        need_code = check_input_code()
        print(need_code)

        if need_code:
            input_code()

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="INFORMAÇÃO RECOLHIDA"]')))
            txt_title_screen = self.driver.find_element_by_xpath('//android.widget.TextView[@text="INFORMAÇÃO RECOLHIDA"]').text
            print(txt_title_screen)
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump check info collected")
            print("Jump check info collected")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="QUAL É A TUA OCUPAÇÃO?"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="QUAL É A TUA OCUPAÇÃO?"]').text
            print(txt_title_screen)

            self.driver.find_element_by_xpath('//android.widget.TextView[@text="Empregado por conta própria"]').click()

            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump check occupation")
            print("Jump check occupation")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="A MINHA MORADA"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="A MINHA MORADA"]').text
            print(txt_title_screen)

            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextAddressLine1').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextAddressLine1').send_keys("Example Avenue")

            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextAddressLine2').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextAddressLine2').send_keys("1")

            self.driver.back()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextZipCode').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextZipCode').send_keys("0000-001")

            self.driver.back()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextCity').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextCity').send_keys("Example City")

            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump check input address")
            print("Jump check input address")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH,
                     '//android.widget.TextView[@text="A tua conta digitalbank! vai ser aberta numa Caixa do ExampleBank."]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="A tua conta digitalbank! vai ser aberta numa Caixa do ExampleBank."]').text
            print(txt_title_screen)
            time.sleep(3)
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnAccept')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').click()
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump check select bank")
            print("Jump check select bank")

        try:
            WebDriverWait(self.driver, 40).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="DOCUMENTOS LEGAIS"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="DOCUMENTOS LEGAIS"]').text
            print(txt_title_screen)
            time.sleep(10)

            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Condições Gerais"]')))

            self.driver.find_element_by_xpath('//android.widget.TextView[@text="Condições Gerais"]').click()

            time.sleep(5)
            '''
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Condições Gerais"]')))

            time.sleep(delay)

            print(self.driver.get_window_size())
            touch = TouchAction(self.driver)
            i = 0
            while i < 60:
                touch.long_press(x=0, y=2000).wait(100).move_to(x=0, y=300).wait(100).release().perform()
                print(i)
                i = i + 1

            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnAccept')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').click()'''

            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH,
                     '//android.widget.TextView[@text="Condições Gerais"]')))
            time.sleep(5)
            scroll = TouchAction(self.driver)

            while True:
                scroll.long_press(x=525, y=1545).move_to(x=525, y=400).release().perform()
                enabled = self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').get_attribute('enabled')
                if enabled == 'true':
                    break
            self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').click()

            '''Start Documents Legais - Second doc'''
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Documentos Legais"]')))
            self.driver.find_element_by_xpath('//android.widget.TextView[@text="Documentos Legais"]').click()

            time.sleep(10)
            print(self.driver.get_window_size())
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Documentos Legais"]')))

            '''touch = TouchAction(self.driver)
            i = 0
            while i < 8:
                touch.long_press(x=0, y=2000).wait(100).move_to(x=0, y=300).wait(100).release().perform()
                touch.long_press(x=0, y=2000).wait(100).release().perform()
                print(i)
                i = i + 1'''
            scroll = TouchAction(self.driver)
            while True:
                scroll.long_press(x=530, y=1545).move_to(x=530, y=400).release().perform()
                enabled = self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').get_attribute('enabled')
                if enabled == 'true':
                    break
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnAccept')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').click()

            time.sleep(8)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="Política de Privacidade digitalbank!"]')))
            self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="Política de Privacidade digitalbank!"]').click()

            time.sleep(3)
            self.driver.find_element_by_xpath('//android.widget.Switch[@text="DESATIVADO"]').click()
            #WebDriverWait(self.driver, delay).until(
            #    EC.visibility_of_element_located(
            #        (By.XPATH, '//android.widget.TextView[@text="Comunicações Personalizadas"]')))
            #self.driver.find_element_by_xpath('//android.widget.TextView[@text="Comunicações Personalizadas"]').click()

            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnContinue')))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnContinue').click()
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump check accept consent")
            print("Jump check accept consent")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="A TUA CONTA ESTÁ A SER VERIFICADA…"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="A TUA CONTA ESTÁ A SER VERIFICADA…"]').text
            print(txt_title_screen)
        except Exception as e:
            log.warning("Jump check wait verify account")
            print("Jump check wait verify account")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="CONTINUAMOS A VERIFICAR A TUA CONTA…"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//android.widget.TextView[@text="CONTINUAMOS A VERIFICAR A TUA CONTA…"]').text
            print(txt_title_screen)
        except Exception as e:
            log.warning("Jump check continue wait verify account")
            print("Jump check wait continue verify account")

        try:
            WebDriverWait(self.driver, 40).until(
                EC.visibility_of_element_located(
                    (By.ID, 'CONGRATS, A TUA CONTA FOI VERIFICADA!')))
            txt_title_screen = self.driver.find_element_by_accessibility_id(
                'CONGRATS, A TUA CONTA FOI VERIFICADA!').text
            print(txt_title_screen)
            self.driver.find_element_by_xpath('//android.widget.TextView[@text="OK"]').click()
        except Exception as e:
            log.warning("Jump check congrats account created")
            print("Jump check congrats account created")

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        current_os = platform.system().lower()
        if current_os == 'windows':
            self.driver.save_screenshot(currentDirectory + "\\Reports\\" + ts + ".png")
        elif current_os == 'darwin':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")
        elif current_os == 'linux':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")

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