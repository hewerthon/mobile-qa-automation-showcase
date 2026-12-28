import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import os
import platform
import time
from appium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import random
from utilities.BaseClass import BaseClass
global last_step
#testCaseLogin = TestLoginAndroid()


class TestSendMoneyIbanInstant(BaseClass):

    '''def test_do_login(self):
        testCaseLogin.driver = self.driver
        testCaseLogin.test_login_android()'''

    def test_sendMoney_iban_instant(self):

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        time.sleep(10)

        log = self.getLogger()
        currentDirectory = os.getcwd()
        delay = self.delay_global()
        print(delay)

        try:
            last_step = 'TRy to do login'
            if WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/digit1"))):
                time.sleep(1)
                input_code()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Not able to do login')

        time.sleep(2)

        try:
            last_step = 'go to option in&out'
            log.info("Option In&Out")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_in_out'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option In&Out not found')

        try:
            last_step = 'option send money'
            log.info('Navigate to option send money')
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/navSendMoney"))).click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Option sendMoney not found")

        try:
            last_step = 'try to do SEPA Transfer'
            log.info("Option SEPA")
            time.sleep(1)
            title = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Enviar por IBAN"]'))).click()
            print(title)

            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/message')))
            title_screenIban = self.driver.find_element_by_id('com.example.mobilebank:id/message').text
            print(title_screenIban)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Option SEPA not found")

        try:
            last_step = 'try to insert number'
            log.info("Sepa number")
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextIban').send_keys(
            'PT50000000000000000000002')
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnNext")))
            time.sleep(2)
            self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Not able to inform SEPA number")

        try:
            last_step = 'try to inform benefecity'
            log.info("Beneficity")
            title_beneficity = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/title'))).text
            print(title_beneficity)
            rnd_text_iban = str(random.randint(1, 10000))
            self.driver.find_element_by_id('inputEditTextName').send_keys('Auto SendIban ' + rnd_text_iban)
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnNext')))
            time.sleep(2)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Not able to insert beneficity")

        try:
            last_step = 'Option to insert value'
            log.info("Insert amount")
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/editAmount")))
            self.driver.find_element_by_id("com.example.mobilebank:id/editAmount").send_keys('5')
            time.sleep(2)
            print(last_step)
            last_step = 'Option to go forward'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnNext")))
            self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
            time.sleep(20)
            print(last_step)
            last_step = 'success screen'
            txt_success = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text= "FEITO!"]'))).text
            print(txt_success)
            time.sleep(1)
            btnCancel = self.driver.find_element_by_id("com.example.mobilebank:id/btnCancel")
            print(last_step)
        except NoSuchElementException as e:
            log.error("Something goes wrong wth SEPA")

        try:
            last_step = 'option sepa proof'
            log.info("SEPA proof")
            self.driver.find_element_by_id("com.example.mobilebank:id/btnProof").click()
            time.sleep(10)
            WebDriverWait(self.driver, delay).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "android.widget.TextView")))
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Operation proof is not displayed or not available")

        self.driver.find_element_by_class_name('android.widget.ImageButton').click()
        time.sleep(1)
        btnCancel.click()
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
