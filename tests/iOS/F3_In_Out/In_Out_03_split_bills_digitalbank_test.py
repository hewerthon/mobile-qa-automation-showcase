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
#from tests.login_ios_test import TestLoginIOS


class Test_03_Split_Bills_DigitalBank_IOS(BaseClass):

    #@pytest.mark.trylast
    @pytest.mark.ios
    def test_03_split_bills_digitalbank_ios(self):

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)

        #self.driver.start_recording_screen()

        delay = self.delay_global()
        print(delay)

        '''try:
            WebDriverWait(self.driver, delay).until(EC.presence_of_element_located((By.XPATH, "//XCUIElementTypeStaticText[@name='Próximo']")))
            TestLoginIOS.test_login_ios()
        except Exception as e:
            print("User is loggin")
            log.warning("User is loggin")
        '''

        log.info("Wait App start")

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

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeStaticText[@name="Esqueci-me!"]')))
            input_code()
        except Exception as e:
            print(e)
            log.warning("Auto insert passcode is working")

        try:
            '''
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeButton[@name="In & Out"]')))
            '''
            '''
            txt_my_digitalbank = self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="My digitalbank!"]').text
            txt_stats = self.driver.find_element_by_accessibility_id('Stats').text
            txt_in_out = self.driver.find_element_by_accessibility_id('In & Out').text
            txt_goals = self.driver.find_element_by_accessibility_id('Goals').text
            txt_settings = self.driver.find_element_by_accessibility_id('Definições').text
            '''
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeButton[@name="In & Out"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="In & Out"]').click()
            log.info("Tap In & Out")
        except NoSuchElementException as e:
            log.error("User is not login")
            print("User is not login")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeStaticText[@name="IN & OUT"]')))
            '''
            title_in_out = self.driver.find_element_by_accessibility_id('IN & OUT').text
            subtitle_out = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="OUT"]').text
            btn_send_money = self.driver.find_element_by_accessibility_id('Enviar dinheiro').text
            btn_payment = self.driver.find_element_by_accessibility_id("Pagamentos").text
            btn_withdraw = self.driver.find_element_by_accessibility_id("Levantar dinheiro").text
            btn_payment_mobilepay = self.driver.find_element_by_accessibility_id("Pagar com MOBILEPAY").text
            subtitle_in = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="IN"]').text
            btn_request_money = self.driver.find_element_by_accessibility_id('Pedir dinheiro').text
            btn_spit_bill = self.driver.find_element_by_accessibility_id('Dividir conta').text
            btn_top_up = self.driver.find_element_by_accessibility_id('Reforço da conta').text
            subtitle_others = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="OTHERS"]').text
            btn_use_multibank = self.driver.find_element_by_accessibility_id('Utilizar MULTIBANCO').text
            btn_recurring_transfer = self.driver.find_element_by_accessibility_id('Transferências recorrentes').text
            btn_direct_debit = self.driver.find_element_by_accessibility_id('Débitos diretos').text
            '''
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Dividir conta"]').click()
        except NoSuchElementException as e:
            log.error("This is not In & Out screen")

        try:
            '''WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@label="Dividir conta"]')))
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Selecionar uma transação"]')))'''
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeTextField[@value="€0"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeTextField[@value="€0"]').send_keys('10')
            #self.driver.find_element_by_xpath('//XCUIElementTypeTextField[@value="Adicionar nota pessoal"]').is_displayed()
            #self.driver.find_element_by_accessibility_id('icn group add photo').is_displayed()
            '''
            def checkDigitalBankContact():
                try:
                    return_ok = self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Criar link e enviar por SMS"]').is_displayed()
                    return True
                except Exception as e:
                    log.info("New contact add is not DigitalBank account")
                    return False
            return_contact_digitalbank = checkDigitalBankContact()
            print(return_contact_digitalbank)
            if return_contact_digitalbank:
                self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Criar link e enviar por SMS"]').click()
            else:
                self.driver.find_element_by_accessibility_id('Próximo').click()
            '''
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeOther[@name="Próximo"]')))
            self.driver.find_element_by_xpath('//XCUIElementTypeOther[@name="Próximo"]').click()
            print("Click next button")
        except NoSuchElementException as e:
            log.error("Jump input values to request money")
            print("Jump input values to request money")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeButton[@name="Permitir acesso"]')))
            txt_title_sync_contact = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Sincronizar os contactos!"]').text
            print(txt_title_sync_contact)
            #txt_subtitle_sync_contact = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Permissão"]').text
            #print(txt_subtitle_sync_contact)
            #btn_allow_access = self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Permitir acesso"]').text
            #btn_maybe_late = self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Mais tarde"]').text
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
            log.warning("Jump allow access to contacts")
            print("Jump allow access to contacts")

        '''
        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeStaticText[@name="“mobilebank QA” Would Like to Send You Notifications"]')))
            #self.driver.find_element_by_accessibility_id('Notifications may include alerts, sounds, and icon badges. These can be configured in Settings.').is_displayed()
            #self.driver.find_element_by_accessibility_id('Don’t Allow').is_displayed()
            #self.driver.find_element_by_accessibility_id('Allow').click()
        except Exception as e:
            print("Jump Alert to allow notification")
            log.warning("Jump Alert to allow notification")
        '''

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeStaticText[@name="Dividir conta com..."]')))
            '''self.driver.find_element_by_accessibility_id('Criar link de pagamento').is_displayed()
            self.driver.find_element_by_accessibility_id('icn search').is_displayed()
            self.driver.find_element_by_accessibility_id('icn add contact').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="PEDIR A:"]').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="OUTROS CONTACTOS"]').is_displayed()'''

            def checkContact():
                try:
                    return_ok = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="+351900000006"]').is_displayed()
                    print(return_ok)
                    return return_ok
                except Exception as e:
                    return False

            return_checkContact = checkContact()
            print(return_checkContact)

            if return_checkContact:
                time.sleep(3)
                self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="+351900000006"]').click()
                WebDriverWait(self.driver, delay).until(
                    EC.element_to_be_clickable((By.XPATH, '//XCUIElementTypeOther[@name="Próximo"]')))
                self.driver.find_element_by_xpath('//XCUIElementTypeOther[@name="Próximo"]').click()
            else:
                #self.driver.find_element_by_accessibility_id('btn close').click()
                self.driver.find_element_by_accessibility_id('icn add contact').click()
                time.sleep(2)
                WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, 'Nome')))
                name_field = self.driver.find_element_by_accessibility_id('Nome')
                name_field.click()
                name_field.send_keys('006')
                tel_field = self.driver.find_element_by_accessibility_id('N.º telemóvel')
                tel_field.click()
                tel_field.send_keys('900000006')
                advance_screen()
        except NoSuchElementException as e:
            print("Jump select contacts in contact list")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//XCUIElementTypeStaticText[@label="Dividir conta"]')))
            '''self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="Incluir-me"]').is_displayed()
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="Coloca off para desativares"]').is_displayed()
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeSwitch[@value="1"]').is_displayed()
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="A minha parte"]').is_displayed()
            self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="006"]').is_displayed()'''
            advance_screen()
        except NoSuchElementException as e:
            print('Jump check title split bill')

        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeStaticText[@name="Ocorreu um erro"]')))
            #txt_subtitle_error = self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Transação Cancelada"]').text
            #print(txt_subtitle_error)
            ts = time.strftime("%Y_%m_%d_%H_%M_%S")
            self.driver.save_screenshot(currentDirectory + "/" + ts + ".png")
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
        except Exception as e:
            print(e)
            log.error("Error operação cancelada")
            print("Jump check happens error")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//XCUIElementTypeStaticText[@name="Paga o que deves"]')))
            txt_success = self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="Paga o que deves"]').text
            print(txt_success)
            self.driver.find_element_by_accessibility_id(
                '//XCUIElementTypeStaticText[@name="Enviar para 1 contacto"]').is_displayed()
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK"]').click()
            time.sleep(3)
            txt_pending_request = self.driver.find_element_by_xpath(
                '//XCUIElementTypeStaticText[@name="Pedidos pendentes"]').text
            print(txt_pending_request)
            self.driver.find_element_by_accessibility_id(
                '//XCUIElementTypeStaticText[@name="1 min atrás"]').is_displayed()
        except ElementNotVisibleException as e:
            log.error("Do not enter success screen")
            print("Jump success screen")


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
    @pytest.fixture(params=[{"firstname": "Alice", "lastname":"Example", "number":"900000010"}, {"firstname": "Bob", "lastname": "Sample", "number": "900000006"}])
    def getData(self, request):
        return request.param