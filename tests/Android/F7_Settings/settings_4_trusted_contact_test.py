import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import os
import time
import platform
from appium.webdriver.common.touch_action import TouchAction
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
#from tests.Android.F1_Login.login_android_test import TestLoginAndroid
from utilities.BaseClass import BaseClass
global last_step
#testCaseLogin = TestLoginAndroid()


class TestAddTrustedContact(BaseClass):

    '''def test_do_login(self):
        testCaseLogin.driver = self.driver
        testCaseLogin.test_login_android()'''

    def test_add_trusted_contact(self):

        log = self.getLogger()
        currentDirectory = os.getcwd()
        delay = self.delay_global()
        print(delay)

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        def syncContacts():
            try:
                sync_contacts = self.driver.find_element_by_id('com.example.mobilebank:id/btnRequest').is_displayed()
                if sync_contacts:
                    self.driver.find_element_by_id('com.example.mobilebank:id/btnRequest').click()
                    allow = self.driver.find_element_by_id('com.android.permissioncontroller:id/permission_allow_button')
                    if allow.is_displayed():
                        allow.click()
                return True

            except Exception as e:
                print(e)
                return False

        time.sleep(10)

        try:
            last_step = 'Do login'
            if WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/digit1"))):
                time.sleep(1)
                input_code()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Not able to do login')

        time.sleep(2)

        try:
            last_step = 'Try to go to settings'
            log.info("Option settings")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_settings'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option settings not found')

        time.sleep(2)

        try:
            last_step = 'Option digitalbank'
            log.info("Option App DigitalBank")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navAppSettings'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option App DigitalBank not found')

        time.sleep(2)

        try:
            last_step = 'Option addrees book'
            log.info("Option address book")
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navAddressBook'))).click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option address book not found')

        time.sleep(2)

        try:
            last_step = 'Sync contacts'
            log.info('list contact')
            time.sleep(2)
            syncContacts()
            titleContacts = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text = "Contactos"]'))).text
            print(titleContacts)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(2)

        try:
            last_step = 'Try to make a trusted contact'
            log.info('Select contact to make a trusted contact')
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'com.example.mobilebank:id/contactImg')))
            self.driver.find_element_by_id('com.example.mobilebank:id/contactImg').click()
            trustedTitle = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text = "Contacto de confiança"]'))).text
            print(trustedTitle)
            optionUnChecked = self.driver.find_element_by_xpath('//android.widget.Switch[@text="DESATIVADO"]')
            if optionUnChecked:
                self.driver.find_element_by_id('com.example.mobilebank:id/activeSwitch').click()
                time.sleep(5)
                codeTitle = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text = "INSERIR CÓDIGO"]'))).text
                print(codeTitle)
                input_code()
                time.sleep(5)
                optionChecked = self.driver.find_element_by_xpath('//android.widget.Switch[@text="ATIVADO"]')
                print(optionChecked)
            else:
                raise Exception('Not able to mark trusted contact')

            print(last_step)

            '''def trustedContact():
                try:
                    optionUnChecked = self.driver.find_element_by_xpath('//android.widget.Switch[@text="DESATIVADO"]')
                    print(optionUnChecked)
                    return True

                except Exception as e:
                    print(e)
                    return False

                returnIsTrusted = trustedContact()
                print(returnIsTrusted)

                if returnIsTrusted:
                    self.driver.find_element_by_id('com.example.mobilebank:id/activeSwitch').click()
                    time.sleep(5)
                    codeTitle = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text = "INSERIR CÓDIGO"]'))).text
                    print (codeTitle)
                    input_code()
                    time.sleep(5)
                    optionChecked = self.driver.find_element_by_xpath('//android.widget.Switch[@text="ATIVADO"]')
                    print(optionChecked)
                else:
                    raise Exception('Not able to mark trusted contact')'''
        except NoSuchElementException as e:
            log.error(e.msg)
            print(e)

        self.driver.close_app()
        log.info('Process ended')
        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        filename = ts
        time.sleep(3)
        current_os = platform.system().lower()

        if current_os == 'windows':
            self.driver.save_screenshot(currentDirectory + "\\Reports\\" + ts + ".png")
        elif current_os == 'darwin':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")
        elif current_os == 'linux':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")