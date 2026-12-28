# -*- coding: utf-8 -*-
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import base64
import os
import time
import pytest
from appium import webdriver
from appium.webdriver.common.touch_action import TouchAction
from bs4 import BeautifulSoup
from urllib.request import urlopen
from selenium.common.exceptions import NoSuchElementException, ElementNotVisibleException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.BaseClass import BaseClass



class Test_02_Create_Contact_MOBILEPAY_IOS(BaseClass):

    #@pytest.mark.trylast
    #@pytest.mark.ios
    def test_02_create_contact_mobilepay_ios(self, getData):

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)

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
        except Exception as e:
            log.error("This enter App digitalbank!")
            print("Jump enter App digitalbank!")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="App digitalbank!"]')))
            txt_title = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="App digitalbank!"]').text
            print(txt_title)
            '''
            self.driver.find_element_by_accessibility_id('Notificações').is_displayed()
            self.driver.find_element_by_accessibility_id('Dark mode').is_displayed()
            self.driver.find_element_by_accessibility_id('Lista de Contactos').is_displayed()
            self.driver.find_element_by_accessibility_id('Alterar código de acesso à App').is_displayed()
            self.driver.find_element_by_accessibility_id('Login com dados biométricos').is_displayed()
            self.driver.find_element_by_accessibility_id('Permissões').is_displayed()
            '''
            self.driver.find_element_by_accessibility_id('Lista de Contactos').click()
            print("Click contact list")
        except NoSuchElementException as e:
            print(e)
            log.error("Jump enter contact list")
            print("Jump enter contact list")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeButton[@name="Permitir acesso"]')))
            txt_title_sync_contact = self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="Sincronizar os contactos!"]').text
            print(txt_title_sync_contact)
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeButton[@name="Permitir acesso"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Permitir acesso"]').click()
            time.sleep(3)
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeStaticText[@name="“mobilebank QA” gostaria de aceder aos seus contactos"]')))
            #self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="“mobilebank QA” gostaria de aceder aos seus contactos"]').is_displayed()
            #self.driver.find_element_by_accessibility_id('É necessário acesso aos contactos para facilitar envios e pedidos de dinheiro').is_displayed()
            #self.driver.find_element_by_accessibility_id('Não permitir').is_displayed()
            self.driver.find_element_by_accessibility_id('OK').click()
        except Exception as e:
            print(e)
            log.warning("Jump allow access to contacts")
            print("Jump allow access to contacts")

        '''
        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeStaticText[@name="“mobilebank QA” Would Like to Send You Notifications"]')))
            #self.driver.find_element_by_accessibility_id(
                'Notifications may include alerts, sounds, and icon badges. These can be configured in Settings.').is_displayed()
            #self.driver.find_element_by_accessibility_id('Don’t Allow').is_displayed()
            #self.driver.find_element_by_accessibility_id('Allow').click()
        except Exception as e:
            print("Jump Alert to allow notification")
            log.warning("Jump Alert to allow notification")
        '''

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeStaticText[@name="Contatos"]')))
            '''
            self.driver.find_element_by_accessibility_id('icn search').is_displayed()
            self.driver.find_element_by_accessibility_id('icn add contact').is_displayed()
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="CONTACTOS PRINCIPAIS"]').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="OUTROS CONTACTOS"]').is_displayed()
            '''

            def checkContact():
                try:
                    time.sleep(3)
                    return_ok = self.driver.find_element_by_xpath(
                        '//XCUIElementTypeStaticText[@name="'+getData['firstname']+'"]').is_displayed()
                    return return_ok
                except Exception as e:
                    return False

            def enterDetail(return_checkContact):

                if return_checkContact:
                    time.sleep(3)
                    contact_197 = self.driver.find_element_by_xpath(
                        '//XCUIElementTypeStaticText[@name="' + getData['firstname'] + '"]').text
                    print(contact_197)
                    self.driver.find_element_by_xpath(
                        '//XCUIElementTypeStaticText[@name="' + getData['firstname'] + '"]').click()

                else:
                    btn_add = self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]')
                    print(btn_add)
                    btn_add[2].click()
                    # self.driver.find_element_by_accessibility_id('icn add contact').click()
                    time.sleep(2)
                    obj_name = self.driver.find_element_by_accessibility_id('Nome')
                    obj_name.click()
                    obj_name.send_keys(getData['firstname'])
                    obj_phone_number = self.driver.find_element_by_accessibility_id('N.º telemóvel')
                    obj_phone_number.click()
                    obj_phone_number.send_keys(getData['number'])
                    advance_screen()
                    time.sleep(3)
                    WebDriverWait(self.driver, delay).until(
                        EC.element_to_be_clickable((By.ID, 'Contacto de confiança')))
                    btn_add = self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]')
                    btn_add[0].click()
                    '''
                    WebDriverWait(self.driver, delay).until(
                        EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeButton[@name="btn close"]')))
                    self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="btn close"]').click()
                    '''

            return_checkContact = checkContact()
            print(return_checkContact)
            enterDetail(return_checkContact)
            log.info("Try create contact")
        except NoSuchElementException as e:
            log.error(e)
            log.warning("Jump create contacts mobilepay")
            print("Jump create contacts mobilepay")

        try:
            time.sleep(3)
            return_checkContact = checkContact()
            print(return_checkContact)
            enterDetail(return_checkContact)

            def get_btn_back():
                btn_add = self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]')
                print(btn_add)
                btn_add[0].click()

            # get_btn_back()
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'Contacto de confiança')))
            # self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="006"]').is_displayed()
            # self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="+351900000006"]').is_displayed()
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeImage[@name="' + getData['lastname'] + '"]').is_displayed()
            print("Check icon MOBILEPAY")
            # self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="icn edit"]').is_displayed()
            # self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]').is_displayed()
            # print("Check icon edit IBAN")
            self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="0"]').is_displayed()
            print("Check switch trust contact")
            # self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="btn back"]').click()
            # print("Check btn back")
            log.info("Success check elements contact")
        except ElementNotVisibleException as e:
            log.error(e)
            log.warning('Jump check detail contact mobilepay')
            print('Jump check detail contact mobilepay')

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeStaticText[@name="Ocorreu um erro"]')))
            #txt_subtitle_error = self.driver.find_element_by_xpath(
            # '//XCUIElementTypeStaticText[@name="Transação Cancelada"]').text
            #print(txt_subtitle_error)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
        except Exception as e:
            log.error("Error operação cancelada")
            print("Jump check happens error")

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        #activity_name = self.driver.current_activity
        filename = ts
        time.sleep(3)
        self.driver.save_screenshot(currentDirectory+"/Reports/Settings_02_Create_Contact_MOBILEPAY_"+ts+".png")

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
    @pytest.fixture(params=[{"firstname": "MOBILEPAY-003", "lastname": "icn-mobilepay-blue", "number": "900000003"}])
    def getData(self, request):
        return request.param