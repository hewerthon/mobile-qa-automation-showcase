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


class Test_05_Profile_View_Changes_IOS(BaseClass):

    #@pytest.mark.trylast
    #@pytest.mark.ios
    def test_05_profile_view_changes_ios(self, getData):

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
            txt_title = self.driver.find_element_by_accessibility_id('App digitalbank!').text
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
            btn_see_profile = self.driver.find_elements_by_xpath('//XCUIElementTypeStaticText[@name="Ver perfil"]')
            print(btn_see_profile)
            btn_see_profile[0].click()
            print("Click profile view")
        except NoSuchElementException as e:
            print(e)
            log.error("Jump enter profile view")
            print("Jump enter profile view")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Perfil"]')))
            txt_title_screen = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Perfil"]').text
            print(txt_title_screen)
            list_icn_edit = self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]')
            print(list_icn_edit)
            list_icn_edit[1].click()
            time.sleep(3)
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Nickname"]')))
            txt_title_screen = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Nickname"]').text
            print(txt_title_screen)
            list_icn_edit = self.driver.find_elements_by_xpath("//*[@type='XCUIElementTypeTextField']")
            print(list_icn_edit)
            list_icn_edit[0].click()
            time.sleep(3)
            list_icn_edit[0].clear()
            time.sleep(3)
            nickname = "Auto Test " + str(number)
            list_icn_edit[0].send_keys(nickname)
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.XPATH, '//XCUIElementTypeButton[@name="Guardar"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Guardar"]').click()
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump edit nickname")
            print("Jump edit nickname")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Perfil"]')))
            txt_title_screen = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Perfil"]').text
            print(txt_title_screen)
            list_icn_edit = self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]')
            print(list_icn_edit)
            list_icn_edit[2].click()
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="MORADA"]')))
            txt_title_screen = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="MORADA"]').text
            print(txt_title_screen)
            list_field_address = self.driver.find_elements_by_xpath("//*[@type='XCUIElementTypeTextField']")
            print(list_field_address)
            #list_field_address[1].click()
            #time.sleep(3)
            #list_field_address[1].clear()
            #time.sleep(3)
            #cep = str(number) + "000"
            #list_field_address[1].send_keys("0000-001")

            list_field_address[2].click()
            time.sleep(3)
            list_field_address[2].clear()
            time.sleep(3)
            list_field_address[2].send_keys("Example Avenue " + str(number))

            list_field_address[3].click()
            time.sleep(3)
            list_field_address[3].clear()
            time.sleep(3)
            list_field_address[3].send_keys(number)

            #list_field_address[4].click()
            #time.sleep(3)
            #list_field_address[4].clear()
            #time.sleep(3)
            #list_field_address[4].send_keys("Example City")

            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.XPATH, '//XCUIElementTypeButton[@name="Guardar"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Guardar"]').click()
            time.sleep(5)
            log.info("Success change profile data")
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump edit address")
            print("Jump edit address")
        '''
        try:
            time.sleep(5)
            print(self.driver.get_window_size())

            def check_close_account():
                try:
                    return_ok = self.driver.find_element_by_xpath(
                        '//XCUIElementTypeStaticText[@name="Fechar conta"]').is_displayed()
                    return return_ok
                except Exception as e:
                    return False
            touch = TouchAction(self.driver)
            touch.press(x=0, y=1000).wait(100).move_to(x=0, y=600).wait(100).release().perform()
            #touch.press(x=0, y=2000).wait(100).release().perform()
            check_return = check_close_account()
            print(check_return)
            #while not check_return:
            #    touch.press(x=0, y=2000).wait(100).move_to(x=0, y=300).wait(100).release().perform()
            #    touch.press(x=0, y=2000).wait(100).release().perform()
            #    #print(i)
            #    #i = i + 1
            #    time.sleep(3)
            #    check_return = check_close_account()
            #    print(check_return)
            #    if check_return:
            #        break
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Perfil"]')))
            txt_title_screen = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Perfil"]').text
            print(txt_title_screen)
            #self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Fechar conta"]').is_displayed()
            #self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Fechar conta"]').click()
            #time.sleep(2)
            #self.driver.find_element_by_accessibility_id('btn close').click()
            self.driver.find_element_by_xpath('(//XCUIElementTypeButton[@name="icn edit"])[3]').click()
            time.sleep(3)
            self.driver.find_element_by_accessibility_id('btn back').click()
            time.sleep(3)
            list_icn_edit = self.driver.find_elements_by_accessibility_id("icn edit")
            print(list_icn_edit)
            list_icn_edit[2].click()
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Profissão"]')))
            txt_title_screen = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Profissão"]').text
            print(txt_title_screen)
            list_profission = ['Empregado por conta própria',
                               'Empregado por conta de outrém',
                               'Estudante',
                               'Reformado',
                               'Desempregado']
            profission_item = random.choice(list_profission)
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="'+profission_item+'"]').click()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.XPATH, '//XCUIElementTypeButton[@name="Guardar"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Guardar"]').click()
            time.sleep(5)
        except ElementClickInterceptedException as e:
            print(e)
            log.warning("Jump edit profession")
            print("Jump edit profession")
        '''

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        #activity_name = self.driver.current_activity
        filename = ts
        time.sleep(3)
        self.driver.save_screenshot(currentDirectory+"/Reports/Settings_04_Profile_View_Changes_"+ts+".png")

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