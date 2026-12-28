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
from utilities.BaseClass_Reset import BaseClass


class Test_00_Login_IOS(BaseClass):

    #@pytest.mark.ios
    @pytest.mark.tryfirst
    def test_00_login_ios(self):

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)


        delay = self.delay_global()
        print(delay)

        #self.driver.start_recording_screen()

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="' + pin_digit + '"]').click()

        log.info("Check button Próximo é apresentado")
        try:
            WebDriverWait(self.driver, delay).until(EC.presence_of_element_located((By.XPATH, "//XCUIElementTypeStaticText[@name='Próximo']")))
            self.driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Próximo']").click()
            self.driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Próximo']").click()
            time.sleep(1)
            self.driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Iniciar']").click()

        except Exception as e:
            log.warning("Jump Banners")
            print("Jump Banners")

        try:
            log.info("Check title Bem vindo é apresentado")
            ''' 
            Disapper IDs release 1.11.2
            
            WebDriverWait(self.driver, delay).until(EC.presence_of_element_located((By.ID, "BEM-VINDO!")))
            txt_title_welcome = self.driver.find_element_by_accessibility_id("BEM-VINDO!").text
            print(txt_title_welcome)
            txt_subtitle_welcome = self.driver.find_element_by_accessibility_id("Insere o n.º telemóvel").text
            print(txt_subtitle_welcome)
            '''
            '''
            txt_country = self.driver.find_element_by_xpath("//XCUIElementTypeTextField[@value='PT +351']").text
            if txt_country != "PT +351":
                self.driver.find_element_by_accessibility_id("Search...").click()
                self.driver.find_element_by_accessibility_id("Search...").send_keys("Portugal")
                time.sleep(1)
                self.driver.find_element_by_accessibility_id("Portugal").click()
            '''
            WebDriverWait(self.driver, delay).until(EC.presence_of_element_located((By.XPATH, "//*[@type='XCUIElementTypeTextField']")))
            phone = self.driver.find_elements_by_xpath("//*[@type='XCUIElementTypeTextField']")
            print(phone)
            phone[1].click()
            phone[1].send_keys("900000015")
            #self.driver.find_element_by_xpath("//XCUIElementTypeTextField[@value='N.º telemóvel']").send_keys(
            #    "900000015")

            # self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Alterar n.º de telemóvel"]').is_displayed()

            #WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
            # (By.XPATH, '//XCUIElementTypeOther[@name="Próximo"]')))
            #self.driver.find_element_by_xpath('//XCUIElementTypeOther[@name="Próximo"]').click()

            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'Avançar')))
            self.driver.find_element_by_accessibility_id('Avançar').click()
        except NoSuchElementException as e:
            print(e)
            log.warning(e)
            print("Jump login new device")
            log.warning("Jump login new device")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.presence_of_element_located((By.ID, 'VERIFICAR N.º')))
            txt_title_sms = self.driver.find_element_by_accessibility_id('VERIFICAR N.º').text
            print(txt_title_sms)

            def get_sms():
                code = ""
                URL = "https://verification.examplebank.example/Sms"
                with urlopen(URL) as html_doc:
                    text_html = html_doc.read()
                    # print(text_html)
                    soup = BeautifulSoup(text_html, "html.parser")
                    for sms in soup.select("tr:nth-child(1) td:nth-child(2)"):
                        code = sms.text.strip()
                        # print(code)
                return code

            code = get_sms()

            self.driver.find_element_by_xpath("//*[@type='XCUIElementTypeTextField']").send_keys(code)
        except NoSuchElementException as e:
            log.warning("Jump Banners")
            print("Jump Banners")

        try:
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(
                    (By.ID, "O código de verificação é inválido.")))
                #EC.visibility_of_element_located((By.ID, "//XCUIElementTypeStaticText[@name='O código de verificação é inválido.']")))
            self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Reenviar código"]').click()
            time.sleep(2)
            code = get_sms()

            self.driver.find_element_by_xpath("//*[@type='XCUIElementTypeTextField']").send_keys(code)
            log.info("SMS code is correct")
        except Exception as e:
            log.warning("SMS code is correct")
            print("Jump SMS code error")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'INSERE O CÓDIGO')))
            txt_title_def_code = self.driver.find_element_by_accessibility_id("INSERE O CÓDIGO").text
            print(txt_title_def_code)
            #self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="icn back button"]').is_displayed()
            #self.driver.find_element_by_accessibility_id("passcodeControl").is_displayed()
            #self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Esqueci-me!"]').is_displayed()

            input_code()

            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'OK, continuar')))
            txt_title_new_device = self.driver.find_element_by_accessibility_id("OK, continuar").text
            print(txt_title_new_device)
            #txt_body_new_device = self.driver.find_element_by_accessibility_id(
            #    "Estás a fazer um novo login na tua conta. Se estiveres a aceder de um novo dispositivo terás de reactivar algumas opções: - Apple Pay - Acesso através de dados biométricos Para ativar novamente, acede ao menu das Definições.").text
            #print(txt_body_new_device)
            #btn_info_new_device = self.driver.find_element_by_accessibility_id("icn faq")
            #btn_close = self.driver.find_element_by_accessibility_id("btn close")
            #self.driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Não, voltar atrás"]').is_displayed()
            self.driver.find_element_by_accessibility_id('OK, continuar').click()
            log.info("Close alert login new device")
        except NoSuchElementException as e:
            print(e)
            log.warning("Jump input code")
            print("Jump input code")

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'Allow')))
            self.driver.find_element_by_accessibility_id('Allow').click()
        except Exception as e:
            log.warning("Jump alert to allow notification")
            print("Jump Alert to allow notification")

        time.sleep(3)

        try:
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//XCUIElementTypeButton[@name="Sair"]')))
            #tutorial_progress = self.driver.find_element_by_id("com.example.mobilebank:id/indicator")
            #self.driver.find_element_by_accessibility_id("BEM-VINDO AO DIGITALBANK!").is_displayed()
            #self.driver.find_element_by_accessibility_id(
            #    "No My digitalbank!, a página principal da tua app, tens novidades e informações sempre atualizadas").is_displayed()
            '''
            self.driver.find_element_by_accessibility_id("Arrow").click()
            self.driver.find_element_by_accessibility_id("Arrow").click()
            self.driver.find_element_by_accessibility_id("Arrow").click()
            self.driver.find_element_by_accessibility_id("Arrow").click()
            '''
            self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Sair"]').click()
            time.sleep(3)
            log.info("Close tutorial")
        except Exception as e:
            log.warning("Jump tutorial screen")
            print("Jump tutorial screen")

        '''
        try:
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '(//XCUIElementTypeButton[@name="icn groups"])[1]')))
            self.driver.find_element_by_xpath('(//XCUIElementTypeButton[@name="icn groups"])[1]').is_displayed()
            self.driver.find_element_by_xpath(
                '(//XCUIElementTypeButton[@name="icn pending request"])[1]').is_displayed()
            self.driver.find_element_by_xpath('(//XCUIElementTypeButton[@name="TOTAL GOALS"])[2]').is_displayed()
        except Exception as e:
            log.warning("Jump Check elements DigitalBank")
            print("Jump Check elements DigitalBank")
        '''

        '''
        touch = TouchAction(self.driver)
        #print(self.driver.get_display_density())
        #print(self.driver.get_window_size())
        touch.press(x=200, y=800).move_to(x=200, y=200).release().perform()
        '''

        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        self.driver.save_screenshot(currentDirectory + "/Reports/Login_00_" +ts+".png")

        '''
        for i in range(5):
            touch = TouchAction(self.driver)
            touch.press(x=200, y=800).move_to(x=200, y=200).release().perform()
            time.sleep(2)
        '''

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
