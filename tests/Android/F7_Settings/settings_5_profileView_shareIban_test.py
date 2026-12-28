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


class TestProfileViewShareIban(BaseClass):

    '''def test_do_login(self):
        testCaseLogin.driver = self.driver
        testCaseLogin.test_login_android()'''

    def test_profile_view_share_Iban(self):

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        time.sleep(10)
        log = self.getLogger()
        currentDirectory = os.getcwd()
        delay = self.delay_global()
        print(delay)

        try:
            last_step = 'try to do login'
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
            last_step = 'Select option digitalbank'
            log.info("Option DigitalBank")
            optionContaDigitalBank = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, "//android.widget.TextView[@text = 'Conta digitalbank!']"))).text
            print(optionContaDigitalBank)
            self.driver.find_element_by_id('com.example.mobilebank:id/navAccountSettings').click()
            time.sleep(1)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            last_step = 'Option info account'
            log.info("Option Info account")
            optionTitleContaDigitalBank = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, "//android.widget.TextView[@text = 'Conta digitalbank!']"))).text
            print(optionTitleContaDigitalBank)
            self.driver.find_element_by_id('com.example.mobilebank:id/navAccountInfo').click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            log.info("Option Share Iban")
            last_step = 'Click to share iban'
            titleProfileAccount = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, "//android.widget.TextView[@text = 'Perfil e conta']"))).text
            print(titleProfileAccount)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnShare').click()
            optionTitleShare = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, "//android.widget.TextView[@text = 'PARTILHAR']"))).text
            print(optionTitleShare)
            elementShare = self.driver.find_elements_by_id('com.example.mobilebank:id/textName')
            elementShare[0].click()
            ibanCode = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, "android:id/content_preview_text"))).text
            print(ibanCode)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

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