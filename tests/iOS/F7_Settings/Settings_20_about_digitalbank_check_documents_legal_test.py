# -*- coding: utf-8 -*-
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import base64
import datetime
import os
import random
import time
import pytest
from datetime import datetime
from appium import webdriver
from appium.webdriver.common.touch_action import TouchAction
from bs4 import BeautifulSoup
from urllib.request import urlopen
from selenium.common.exceptions import NoSuchElementException, \
    ElementClickInterceptedException, \
    ElementNotVisibleException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.BaseClass import BaseClass


class Test_20_About_DigitalBank_Check_Documents_Legals_IOS(BaseClass):

    #@pytest.mark.trylast
    #@pytest.mark.ios
    def test_20_about_digitalbank_check_documents_legals_ios(self, getData):

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)

        number = random.randrange(1000, 9999, 4)
        print(number)

        now = datetime.now()
        print("now =", now)
        dt_string = now.strftime("%Y-%m-%d-%H-%M-%S")

        #self.driver.start_recording_screen()

        delay = self.delay_global()
        print(delay)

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

        log.info("Wait App start")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'Definições')))
            self.driver.find_element_by_accessibility_id('Definições').click()
            log.info("Tap Settigns")
        except NoSuchElementException as e:
            print(e)
            log.error("User is not login")
            print("User is not login")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'Cartões')))
            #touch = TouchAction(self.driver)
            #touch.press(x=0, y=800).wait(100).move_to(x=0, y=200).wait(100).release().perform()
            time.sleep(3)
            txt_title = self.driver.find_element_by_accessibility_id('Sobre o digitalbank!').text
            print(txt_title)
            #self.driver.find_element_by_accessibility_id('icn copy').click()
            '''
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Ver perfil"]').is_displayed()
            btn_cards = self.driver.find_element_by_accessibility_id('Cartões').text
            btn_apple_pay = self.driver.find_element_by_accessibility_id('Conta digitalbank!').text
            btn_profile = self.driver.find_element_by_accessibility_id('Outras contas').text
            btn_app_digitalbank = self.driver.find_element_by_accessibility_id('App digitalbank!').text
            btn_invite_friends = self.driver.find_element_by_accessibility_id('#Convidar amigos').text
            btn_about_digitalbank = self.driver.find_element_by_accessibility_id('Sobre o digitalbank!').text
            btn_help = self.driver.find_element_by_accessibility_id('Ajuda?').text
            btn_logout = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Log out"]').text
            '''
            self.driver.find_element_by_accessibility_id('Conta digitalbank!').click()
        except NoSuchElementException as e:
            print(e)
            log.error("This enter Conta digitalbank!")
            print("Jump enter Conta digitalbank!")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Documentos legais')))
            txt_title = self.driver.find_element_by_accessibility_id('Documentos legais').text
            print(txt_title)
            time.sleep(3)
            self.driver.find_element_by_accessibility_id('Documentos legais').click()
            time.sleep(5)
        except NoSuchElementException as e:
            print(e)
            log.error("Jump check Documentos legais")
            print("Jump check Documentos legais")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Condições gerais da App')))
            time.sleep(3)
            txt_title = self.driver.find_element_by_accessibility_id('Condições gerais da App').text
            print(txt_title)
            self.driver.find_element_by_accessibility_id('Condições gerais da App').click()
            time.sleep(5)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(
                currentDirectory + "/Reports/Settings_20_About_DigitalBank_Documents_1_" + ts + ".png")
            def get_btn_back():
                btn_add = self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]')
                print(btn_add)
                btn_add[0].click()
            get_btn_back()
            #self.driver.find_element_by_accessibility_id('btn back').click()

            ''' #Comment because have bug in download document
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Condições Gerais da App')))
            self.driver.find_element_by_accessibility_id('Condições Gerais da App').click()
            time.sleep(5)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(
                currentDirectory + "/Reports/Settings_20_About_DigitalBank_Documents_2_" + ts + ".png")
            self.driver.find_element_by_accessibility_id('btn back').click()'''

            '''WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Ficha de Informação Normalizada')))
            self.driver.find_element_by_accessibility_id('Ficha de Informação Normalizada').click()
            time.sleep(5)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(
                currentDirectory + "/Reports/Settings_20_About_DigitalBank_Documents_3_" + ts + ".png")
            get_btn_back()'''
            #self.driver.find_element_by_accessibility_id('btn back').click()

            '''WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Ficha de Informação ao Depositante')))
            self.driver.find_element_by_accessibility_id('Formulário de Informação ao Depositante').click()
            time.sleep(5)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(
                currentDirectory + "/Reports/Settings_20_About_DigitalBank_Documents_4_" + ts + ".png")
            get_btn_back()'''
            #self.driver.find_element_by_accessibility_id('btn back').click()

            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Documento de Informação sobre Comissões')))
            self.driver.find_element_by_accessibility_id('Documento de Informação sobre Comissões').click()
            time.sleep(5)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(
                currentDirectory + "/Reports/Settings_20_About_DigitalBank_Documents_5_" + ts + ".png")
            get_btn_back()
            #self.driver.find_element_by_accessibility_id('btn back').click()

            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Politica de privacidade')))
            self.driver.find_element_by_accessibility_id('Politica de privacidade').click()
            time.sleep(5)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(
                currentDirectory + "/Reports/Settings_20_About_DigitalBank_Documents_6_" + ts + ".png")
            get_btn_back()
            #self.driver.find_element_by_accessibility_id('btn back').click()

            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Preçário')))
            self.driver.find_element_by_accessibility_id('Preçário').click()
            time.sleep(5)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(
                currentDirectory + "/Reports/Settings_20_About_DigitalBank_Documents_7_" + ts + ".png")
            get_btn_back()
            #self.driver.find_element_by_accessibility_id('btn back').click()
            log.info("Success check documents")
        except ElementNotVisibleException as e:
            print(e)
            log.error("Jump check About digitalbank! screen")
            print("Jump check About digitalbank! screen")

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        #activity_name = self.driver.current_activity
        filename = ts
        time.sleep(3)
        self.driver.save_screenshot(currentDirectory+"/Reports/Settings_20_About_DigitalBank_Check_Documents_"+ts+".png")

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

    #@pytest.fixture(params=[("Alice", "Example", "900000010"), ("Bob", "Sample", "900000006")])
    @pytest.fixture(params=[{"firstname": "017", "img": "icn-list-iban-blue", "number": "900000017", "iban": "PT50 0000 0000 0000 0000 0000 1"}])
    def getData(self, request):
        return request.param