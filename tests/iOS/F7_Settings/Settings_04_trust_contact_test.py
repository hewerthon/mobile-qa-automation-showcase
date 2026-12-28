# -*- coding: utf-8 -*-
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import base64
import os
import random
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



class Test_04_Trust_Contact_IOS(BaseClass):

    #@pytest.mark.trylast
    #@pytest.mark.ios
    def test_04_trust_contact_ios(self, getData):

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)

        number = random.randrange(1000, 9999, 4)
        print(number)
        telemovel_number = "90000" + str(number)
        print(telemovel_number)

        #self.driver.start_recording_screen()

        delay = self.delay_global()
        print(delay)

        def input_code():
            '''
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeImage[@name="icn-digitalbank-lock-screen-logo"]').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeOther[@name="passcodeControl"]').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Esqueci-me!"]').is_displayed()
            '''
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
            #self.driver.find_element_by_accessibility_id('Don’t Allow').is_displayed()
            #self.driver.find_element_by_accessibility_id('Allow').click()
        except Exception as e:
            print("Jump Alert to allow notification")
            log.warning("Jump Alert to allow notification")
        '''

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Contatos"]')))

            def checkContact():
                try:
                    xpath_contact = ''
                    return_ok = self.driver.find_element_by_accessibility_id("TRUST-" + str(number)).is_displayed()
                    return return_ok
                except Exception as e:
                    return False

            def enterDetail(return_checkContact):

                if return_checkContact:
                    print("Entrou no IF contact exist")
                    time.sleep(3)
                    contact_197 = self.driver.find_element_by_accessibility_id("TRUST-" + str(number)).text
                    print(contact_197)
                    self.driver.find_element_by_accessibility_id("TRUST-" + str(number)).click()

                else:
                    print("Entrou no Else to create contact")
                    btn_add = self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]')
                    #print(btn_add)
                    btn_add[2].click()
                    time.sleep(5)
                    WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'Nome')))
                    obj_name = self.driver.find_element_by_accessibility_id('Nome')
                    obj_name.click()
                    obj_name.send_keys("TRUST-" + str(number))
                    obj_phone_number = self.driver.find_element_by_accessibility_id('N.º telemóvel')
                    obj_phone_number.click()
                    obj_phone_number.send_keys(telemovel_number)
                    advance_screen()
                    time.sleep(3)
                    WebDriverWait(self.driver, delay).until(
                        EC.element_to_be_clickable((By.ID, 'Contacto de confiança')))
                    btn_add = self.driver.find_elements_by_xpath('//XCUIElementTypeButton[@name="v2"]')
                    btn_add[0].click()

            return_checkContact = checkContact()
            print(return_checkContact)
            enterDetail(return_checkContact)
            log.info("Try create contact")
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump create contacts IBAN")
            print("Jump create contacts IBAN")

        try:
            time.sleep(3)
            return_checkContact = checkContact()
            print(return_checkContact)
            enterDetail(return_checkContact)

            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'Contacto de confiança')))
            print("Contact detail")

            ''' This is check if contact is trusted
            def check_contact_trust():
                try:
                    return_ok = self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="0"').is_displayed()
                    print(return_ok)
                    return return_ok
                except Exception as e:
                    print("Contact is trusted")
                    return False

            exist_iban = check_contact_trust()
            print(exist_iban)

            if exist_iban:
                btn_iban = self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="0"]')
                print(btn_iban)
                btn_iban.click()
            '''

            self.driver.find_element_by_accessibility_id(
                'Contacto de confiança, Ativa para poderes enviar montantes superiores para este contacto sem autenticação adicional').click()
            WebDriverWait(self.driver, 90).until(
                EC.presence_of_element_located((By.ID, 'INSERE O CÓDIGO')))
            txt_title_sms = self.driver.find_element_by_accessibility_id('INSERE O CÓDIGO').text
            print(txt_title_sms)
            input_code()
            WebDriverWait(self.driver, 90).until(
                EC.presence_of_element_located((By.ID, 'Insere o código')))
            txt_title_sms = self.driver.find_element_by_accessibility_id('Insere o código').text
            print(txt_title_sms)

            def get_challenger():
                code = ""
                URL = "https://verification.examplebank.example/AuthorizationChallenges"
                with urlopen(URL) as html_doc:
                    text_html = html_doc.read()
                    # print(text_html)
                    soup = BeautifulSoup(text_html, "html.parser")

                    for sms in soup.select("tr:nth-child(2) td:nth-child(3)"):
                        code = sms.text.strip()
                        print(code)
                return code

            code = get_challenger()

            self.driver.find_element_by_xpath("//*[@type='XCUIElementTypeTextField']").send_keys(code)

            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'Contacto de confiança')))
            #trust_ok = self.driver.find_element_by_xpath('//XCUIElementTypeSwitch[@value="1"').is_displayed()
            #print("Contact is trust? " + trust_ok)

            log.info("Success check elements contact")
        except ElementNotVisibleException as e:
            print(e)
            log.warning('Jump check detail contact iban')
            print('Jump check detail contact iban')

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Ocorreu um erro"]')))
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
        except Exception as e:
            print(e)
            log.error("Error operação cancelada")
            print("Jump check happens error")

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        #activity_name = self.driver.current_activity
        filename = ts
        time.sleep(3)
        self.driver.save_screenshot(currentDirectory+"/Reports/Settings_03_Create_Contact_Iban_"+ts+".png")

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
    @pytest.fixture(params=[{
        "firstname": "IBAN-016", "lastname": "icn-list-iban-blue", "number": "900000016",
        "iban": "PT50 0000 0000 0000 0000 0000 1"}])
    def getData(self, request):
        return request.param