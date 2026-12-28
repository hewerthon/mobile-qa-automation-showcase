import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import os
import time
import platform
import unittest
from unittest import TestCase
import pytest
from appium.webdriver.common.touch_action import TouchAction
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
#from tests.Android.F1_Login.login_android_test import TestLoginAndroid
from utilities.BaseClass import BaseClass
global last_step
#testCaseLogin = TestLoginAndroid()


class TestAddMOBILEPAYContact(BaseClass):

    '''def test_do_login(self):
        testCaseLogin.driver = self.driver
        testCaseLogin.test_login_android()'''

    def test_add_MOBILEPAY_contact(self):

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        time.sleep(10)

        log = self.getLogger()
        currentDirectory = os.getcwd()
        delay = self.delay_global()
        print(delay)

        try:
            last_step = 'do login'
            if WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/digit1"))):
                time.sleep(1)
                input_code()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Not able to do login')

        time.sleep(2)

        try:
            last_step ='navigate to settings option'
            log.info("Option settings")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_settings'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option settings not found')

        time.sleep(2)

        try:
            log.info("Option App DigitalBank")
            last_step = 'select option digitalbank'
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navAppSettings'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option App DigitalBank not found')

        time.sleep(2)

        try:
            last_step = 'option address book'
            log.info("Option address book")
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navAddressBook'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option address book not found')

        time.sleep(2)

        def syncContacts():
            try:
                sync_contacts = self.driver.find_element_by_id('com.example.mobilebank:id/btnRequest')
                print(sync_contacts)
                return True

            except Exception as e:
                print(e)
                return False

            return_sync_contacts = syncContacts()
            print(return_sync_contacts)

            if return_sync_contacts:
                self.driver.find_element_by_id('com.example.mobilebank:id/btnRequest').click()
                allow = self.driver.find_element_by_xpath('//android.widget.Button[@text="PERMITIR"]')
                if allow.is_displayed():
                    allow.click()

        try:
            log.info('list contact')
            last_step = 'check contacts list'
            time.sleep(2)
            titleContacts = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text = "Contactos"]'))).text
            print(titleContacts)
            print(last_step)

        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(2)

        try:
            log.info('add MOBILEPAY contacts')
            last_step = 'try to add MOBILEPAY contact'
            self.driver.find_element_by_id('com.example.mobilebank:id/action_add').click()

            addContTitle = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text = "ADICIONAR CONTACTO"]'))).text
            print(addContTitle)

            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextContactName').send_keys('004')
            txt_country = self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").text
            print("Country code " + txt_country)
            if txt_country != "PT +351":
                self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").click()
                WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/search_src_text')))
                self.driver.find_element_by_id('com.example.mobilebank:id/search_src_text').send_keys('Portugal')
                time.sleep(2)
                self.driver.find_element_by_xpath("//android.widget.TextView[@text='Portugal']").click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextPhoneNumber').send_keys('900000004')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnSaveContact")))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnSaveContact').click()

            time.sleep(1)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            log.info('check contact added')
            last_step = 'verify if mobilepay contact was added'
            btnBack = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.ImageButton[@index=0]')))
            btnBack.click()
            time.sleep(3)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/action_search'))).click()
            time.sleep(2)
            self.driver.find_element_by_class_name('android.widget.EditText').send_keys('004')

            listIcons = self.driver.find_elements_by_id('com.example.mobilebank:id/imageCapabilityMobilePay')
            print(len(listIcons))

            if len(listIcons) > 0:
                WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                    (By.ID, 'com.example.mobilebank:id/imageCapabilityMobilePay')))

            else:
                raise Exception ('Image MOBILEPAY not found')
            print(last_step)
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