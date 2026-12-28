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


class Test_25_logout_IOS(BaseClass):

    #@pytest.mark.trylast
    #@pytest.mark.ios
    def test_25_logout_ios(self, getData):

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
            log.error("User is not login")
            print("User is not login")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'Cartões')))
            #txt_title = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Partilhar"]').text
            time.sleep(3)
            #print(txt_title)
            touch = TouchAction(self.driver)
            touch.press(x=300, y=800).wait(100).move_to(x=300, y=600).wait(100).release().perform()
            time.sleep(3)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeButton[@name="Log out"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Log out"]').click()
            #self.driver.find_elements_by_accessibility_id('Só neste dispositivo')
            #self.driver.find_elements_by_accessibility_id('Em todos os dispositivos')
            #self.driver.find_elements_by_accessibility_id('Cancelar')
        except ElementNotVisibleException as e:
            print(e)
            log.error("Jump do logout")
            print("Jump do logout")

        try:
            self.driver.find_elements_by_accessibility_id('Só neste dispositivo')
            self.driver.find_elements_by_accessibility_id('Em todos os dispositivos')
            self.driver.find_elements_by_accessibility_id('Cancelar')
            self.driver.find_element_by_accessibility_id('Só neste dispositivo').click()
            log.info("Success do logout")
        except Exception as e:
            print(e)
            log.info("Jump do logout only this device")
            print("Jump do logout only this device")

        try:
            WebDriverWait(self.driver, delay).until(EC.presence_of_element_located((By.ID, "Avançar")))
            txt_title_welcome = self.driver.find_element_by_accessibility_id("Avançar").text
            print(txt_title_welcome)
            log.info("Success check welcome screen")
        except ElementNotVisibleException as e:
            print(e)
            log.warning("Jump check welcome screen")
            print("Jump edit check welcome screen")

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        #activity_name = self.driver.current_activity
        filename = ts
        time.sleep(3)
        self.driver.save_screenshot(currentDirectory+"/Reports/"+ts+".png")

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