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


class Test_14_Notifications_IOS(BaseClass):

    #@pytest.mark.trylast
    #@pytest.mark.ios
    def test_14_notifications_ios(self, getData):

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
                EC.visibility_of_element_located((By.ID, 'App digitalbank!')))
            #touch = TouchAction(self.driver)
            #touch.press(x=0, y=500).wait(100).move_to(x=0, y=200).wait(100).release().perform()
            time.sleep(3)
            txt_title = self.driver.find_element_by_accessibility_id('App digitalbank!').text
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
            self.driver.find_element_by_accessibility_id('App digitalbank!').click()
        except NoSuchElementException as e:
            print(e)
            log.error("This enter App digitalbank!")
            print("Jump enter App digitalbank!")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Notificações')))
            txt_title = self.driver.find_element_by_accessibility_id('Notificações').text
            print(txt_title)
            '''
            self.driver.find_element_by_accessibility_id('Dark mode').is_displayed()
            self.driver.find_element_by_accessibility_id('Alterar código de acesso à App').is_displayed()
            self.driver.find_element_by_accessibility_id('Login com dados biométricos').is_displayed()
            
            '''
            self.driver.find_element_by_accessibility_id('Notificações').click()
            log.info("Access notification screen")
        except NoSuchElementException as e:
            print(e)
            log.error("Jump enter App digitalbank!")
            print("Jump enter App digitalbank!")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Informações via push')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('Informações via push').text
            print(txt_title_screen)
            self.driver.find_element_by_accessibility_id('Transações via push').is_displayed()
            self.driver.find_element_by_accessibility_id('Comunicação de produtos digitalbank! via push').is_displayed()
            self.driver.find_element_by_accessibility_id('Comunicação de produtos digitalbank! via e-mail').is_displayed()
            switchs = self.driver.find_elements_by_xpath('//*[@type="XCUIElementTypeSwitch"]')
            switchs[0].click()
            time.sleep(1)
            switchs[1].click()
            time.sleep(1)
            switchs[2].click()
            time.sleep(3)
            #WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
            #    (By.ID, 'Aceitar')))
            #self.driver.find_element_by_accessibility_id('Aceitar').click()
            switchs[3].click()
            time.sleep(1)
            ''' If value is 1 so permission is enable '''
            '''
            def check_permission():
                try:
                    switch = self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="1"]').is_displayed()
                    return switch
                except Exception as e:
                    print("Not find switch enable")
                    return False
            enable_switch = check_permission()
            if enable_switch:
                self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="1"]').click()
            elif not enable_switch:
                self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="0"]').click()
            '''
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Guardar alterações"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Guardar alterações"]').click()
            log.info("Success change notifications")
        except ElementNotVisibleException as e:
            print(e)
            log.warning("Jump check notification")
            print("Jump check notifications")

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        #activity_name = self.driver.current_activity
        filename = ts
        time.sleep(3)
        self.driver.save_screenshot(currentDirectory+"/Reports/Settings_14_Notifications"+ts+".png")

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