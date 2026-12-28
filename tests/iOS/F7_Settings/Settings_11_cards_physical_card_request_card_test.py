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


class Test_11_Cards_physical_card_request_card_IOS(BaseClass):

    #@pytest.mark.trylast
    #@pytest.mark.ios
    def test_11_cards_physical_card_request_card_ios(self, getData):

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
            txt_title = self.driver.find_element_by_accessibility_id('Cartões').text
            print(txt_title)
            # self.driver.find_element_by_accessibility_id('icn copy').click()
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
            self.driver.find_element_by_accessibility_id('Cartões').click()
        except NoSuchElementException as e:
            print(e)
            log.error("This enter Cards")
            print("Jump enter Cards")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Cartões"]')))
            txt_title = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Cartões"]').text
            print(txt_title)
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Virtual Débito"]').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="v2"]').is_displayed()
            self.driver.find_element_by_accessibility_id('Ativo, Coloca off para desativares o cartão').is_displayed()
            self.driver.find_element_by_accessibility_id('Controlos de segurança').is_displayed()
            self.driver.find_element_by_accessibility_id('PIN do Cartão').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Cancelar cartão"]').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="v2"]').click()
        except NoSuchElementException as e:
            print(e)
            log.error("Jump enter check virtual card")
            print("Jump enter check virtual card")

        try:
            print(self.driver.get_window_size())
            touch = TouchAction(self.driver)
            i = 0
            while i < 1:
                touch.press(x=500, y=200).wait(100).move_to(x=200, y=200).wait(100).release().perform()
                print(i)
                i = i + 1
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Cartão a caminho!')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('Cartão a caminho!').text
            print(txt_title_screen)
        except Exception as e:
            print(e)
            log.warning("Jump check physical card was asked")
            print("Jump check physical card was asked")

        try:
            print(self.driver.get_window_size())
            touch = TouchAction(self.driver)
            i = 0
            while i < 1:
                touch.press(x=500, y=0).wait(100).move_to(x=0, y=0).wait(100).release().perform()
                print(i)
                i = i + 1
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeButton[@name="Pedir um cartão sem custos"]')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('Cartão físico').text
            print(txt_title_screen)
            self.driver.find_element_by_accessibility_id('icn_mastercard').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="add card button"]').is_displayed()
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeButton[@name="Pedir um cartão sem custos"]').is_displayed()
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeButton[@name="Pedir um cartão sem custos"]').click()
        except ElementNotVisibleException as e:
            print(e)
            log.warning("Jump check physical card")
            print("Jump edit check physical card")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Morada de envio"]')))
            txt_title_screen = self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="Morada de envio"]').text
            print(txt_title_screen)
            self.driver.find_element_by_accessibility_id('Que nome queres ver no cartão?').is_displayed()
            self.driver.find_element_by_xpath('//*[@type="XCUIElementTypeTextField"]').is_displayed()
            self.driver.find_element_by_xpath(
                '//*[@type="XCUIElementTypeTextField"]').send_keys("Alice Example")
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'Próximo')))
            self.driver.find_element_by_accessibility_id('Próximo').click()
        except ElementNotVisibleException as e:
            print(e)
            log.warning("Jump check input name in card")
            print("Jump edit check input name in card")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Nome a colocar no cartão')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('Nome a colocar no cartão').text
            print(txt_title_screen)

            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.XPATH, '//XCUIElementTypeButton[@name="Confirmar"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Confirmar"]').click()
        except ElementNotVisibleException as e:
            print(e)
            log.warning("Jump check input name in card")
            print("Jump edit check input name in card")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'Morada de envio')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('Morada de envio').text
            print(txt_title_screen)
            self.driver.find_element_by_accessibility_id('Para onde enviamos o teu novo cartão?').is_displayed()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'Próximo')))
            self.driver.find_element_by_accessibility_id('Próximo').click()
        except ElementNotVisibleException as e:
            print(e)
            log.warning("Jump check confirm request card")
            print("Jump edit check confirm request card")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'O teu cartão está a caminho')))
            txt_title_screen = self.driver.find_element_by_accessibility_id('O teu cartão está a caminho').text
            print(txt_title_screen)
            self.driver.find_element_by_accessibility_id('Deverá chegar entre 5 a 10 dias úteis').is_displayed()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.XPATH, '//XCUIElementTypeButton[@name="OK"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
            log.info("Success check virtual card is requested")
        except ElementNotVisibleException as e:
            print(e)
            log.warning("Jump check confirm request card")
            print("Jump edit check confirm request card")

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        #activity_name = self.driver.current_activity
        filename = ts
        time.sleep(3)
        self.driver.save_screenshot(currentDirectory+"/Reports/Settings_11_Cards_Physical_Card_Request_Card_"+ts+".png")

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