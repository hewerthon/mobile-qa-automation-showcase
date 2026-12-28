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

    # @pytest.mark.trylast
    def test_02_onboarding_2_after_call(self):

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)

        x_btn = '//XCUIElementTypeButton[@name='
        x_text = '//XCUIElementTypeStaticText[@name='
        x_img = ''
        x_other = '/XCUIElementTypeOther[@name='
        x_switch_0 = '//XCUIElementTypeSwitch[@value="0"]'
        x_switch_1 = '//XCUIElementTypeSwitch[@value="1"]'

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
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeImage[@name="icn-digitalbank-lock-screen-logo"]').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeOther[@name="passcodeControl"]').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Esqueci-me!"]').is_displayed()
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="' + pin_digit + '"]').click()

        def advance_screen():
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'Próximo')))
            self.driver.find_element_by_accessibility_id('Próximo').click()

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeButton[@name="1"]')))
            input_code()
        except Exception as e:
            print(e)
            log.warning("Auto insert passcode is working")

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

        time.sleep(3)

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeButton[@name="Allow"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Allow"]').click()
        except Exception as e:
            log.info("Jump check permission")
            print("Jump check permission")

        time.sleep(3)

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.ID, 'INFORMAÇÃO RECOLHIDA')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('INFORMAÇÃO RECOLHIDA').text
            print(txt_title_screen)
            log.info(txt_title_screen)
            advance_screen()
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            log.warning("Jump check info collected")
            print("Jump check info collected")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'Empregado por conta própria')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('Empregado por conta própria').text
            print(txt_title_screen)
            log.info(txt_title_screen)

            self.driver.find_element_by_accessibility_id('Empregado por conta própria').click()

            advance_screen()
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            print("Jump check occupation")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'A MINHA MORADA')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('A MINHA MORADA').text
            print(txt_title_screen)

            self.driver.find_element_by_accessibility_id('Código Postal').click()
            self.driver.find_element_by_accessibility_id('Código Postal').send_keys("0000-001")

            self.driver.find_element_by_accessibility_id('Endereço').click()
            self.driver.find_element_by_accessibility_id('Endereço').send_keys("Example Avenue")

            self.driver.find_element_by_accessibility_id('N.º de Porta / Andar').click()
            self.driver.find_element_by_accessibility_id('N.º de Porta / Andar').send_keys("1")

            self.driver.find_element_by_accessibility_id('Cidade').click()
            self.driver.find_element_by_accessibility_id('Cidade').send_keys("Example City")

            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(currentDirectory + "/Reports/Onboarding_02_After_Call_Address" + ts + ".png")

            advance_screen()
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            print("Jump check input address")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.ID, 'A tua conta digitalbank! vai ser aberta numa Caixa do ExampleBank.')))
            txt_title_screen = self.driver.find_element_by_accessibility_id(
                'A tua conta digitalbank! vai ser aberta numa Caixa do ExampleBank.').text
            print(txt_title_screen)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(currentDirectory + "/Reports/Onboarding_02_After_Call_Box" + ts + ".png")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeButton[@name="Escolher esta Caixa"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Escolher esta Caixa"]').click()
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            print("Jump check select bank")

        try:
            WebDriverWait(self.driver, 40).until(
                EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeStaticText[@name="DOCUMENTO LEGAIS"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="DOCUMENTO LEGAIS"]').text
            print(txt_title_screen)
            time.sleep(10)

            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(currentDirectory + "/Reports/Onboarding_02_After_Call_Docs" + ts + ".png")

            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'condições gerais')))

            self.driver.find_element_by_accessibility_id('condições gerais').click()

            time.sleep(10)

            #print(self.driver.get_window_size())
            touch = TouchAction(self.driver)

            i = 0
            while i < 8:
                touch.press(x=200, y=850).wait(100).move_to(x=200, y=300).wait(100).release().perform()
                print(i)
                i = i + 1

            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(currentDirectory + "/Reports/Onboarding_02_After_Call_Doc_1" + ts + ".png")

            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeButton[@name="Aceito"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Aceito"]').click()

            '''Start Documents Legais - Second doc'''
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.ID, 'Fichas de Informação Normalizadas, o Formulário de Informação ao Depositante e o Documento de Informação sobre Comissões')))
            self.driver.find_element_by_accessibility_id(
                'Fichas de Informação Normalizadas, o Formulário de Informação ao Depositante e o Documento de Informação sobre Comissões').click()

            time.sleep(10)

            #print(self.driver.get_window_size())
            touch = TouchAction(self.driver)
            i = 0
            while i < 5:
                touch.press(x=200, y=850).wait(100).move_to(x=200, y=300).wait(100).release().perform()
                print(i)
                i = i + 1
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(currentDirectory + "/Reports/Onboarding_02_After_Call_Doc_2" + ts + ".png")

            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeButton[@name="Aceito"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Aceito"]').click()

            time.sleep(10)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeSwitch[@value="0"]')))
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeSwitch[@value="0"]').click()

            time.sleep(3)
            self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="0"]').click()
            #WebDriverWait(self.driver, delay).until(
            #    EC.visibility_of_element_located(
            #        (By.XPATH, '//android.widget.TextView[@text="Comunicações Personalizadas"]')))
            #self.driver.find_element_by_xpath('//android.widget.TextView[@text="Comunicações Personalizadas"]').click()

            advance_screen()
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            log.warning("Jump check accept consent")
            print("Jump check accept consent")

        try:
            WebDriverWait(self.driver, 40).until(
                EC.visibility_of_element_located(
                    (By.ID, 'A TUA CONTA ESTÁ A SER VERIFICADA…')))
            txt_title_screen = self.driver.find_element_by_accessibility_id(
                'A TUA CONTA ESTÁ A SER VERIFICADA…').text
            print(txt_title_screen)
        except NoSuchElementException as e:
            log.warning(e)
            log.warning("Jump check wait verify account")
            print("Jump check wait verify account")

        try:
            WebDriverWait(self.driver, 40).until(
                EC.visibility_of_element_located(
                    (By.ID, 'Continuamos a verificar a tua conta…')))
                    #(By.XPATH, '//XCUIElementTypeStaticText[@name="Continuamos a verificar a tua conta…"]')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('Continuamos a verificar a tua conta…').text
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
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
        except Exception as e:
            log.warning("Jump check congrats account created")
            print("Jump check congrats account created")

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        self.driver.save_screenshot(currentDirectory + "/Reports/Onboarding_02_After_Call_" + ts + ".png")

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