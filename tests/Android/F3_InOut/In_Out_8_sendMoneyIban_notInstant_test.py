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


class TestSendMoneyIbanNotInstant(BaseClass):

    def test_sendMoneyIban_notInst(self):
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
            last_step = 'go to in & out'
            log.info("Option In&Out")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_in_out'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option In&Out not found')

        try:
            last_step = 'selected option send money'
            log.info('Navigate to option send money')
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/navSendMoney"))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Option sendMoney not found")

        try:
            log.info("Option SEPA")
            time.sleep(1)
            last_step = 'selecting option IBAN'
            title = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Enviar por IBAN"]'))).click()
            print(title)
            print(last_step)
            #self.driver.find_element_by_id('com.example.mobilebank:id/imageIcon').click()
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/message')))
            title_screenIban = self.driver.find_element_by_id('com.example.mobilebank:id/message').text
            print(title_screenIban)
        except NoSuchElementException as e:
            log.error("Option SEPA not found")

        try:
            log.info("Sepa number")
            last_step = 'inserting iban code'
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextIban').send_keys(
            'PT50000000000000000000002')
            print(last_step)
            last_step = 'try to go forward'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnNext")))
            time.sleep(2)
            self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Not able to inform SEPA number")

        try:
            log.info("Beneficity")
            title_beneficity = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/title'))).text
            print(title_beneficity)
            rnd_text_iban = str(random.randint(1, 10000))
            last_step = 'try to inserting beneficity name'
            self.driver.find_element_by_id('inputEditTextName').send_keys('Auto SendIban ' + rnd_text_iban)
            print(last_step)
            last_step = 'try to go forward'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnNext')))
            time.sleep(2)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnNext').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Not able to insert beneficity")

        try:
            last_step = 'selecting option to send money immediately'
            log.info("Insert amount and inform immediate Transfer")
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/switchImmediateTransfer")))
            self.driver.find_element_by_id('com.example.mobilebank:id/switchImmediateTransfer').click()
            time.sleep(1)
            print(last_step)
            last_step = 'inserting a values'

            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/editAmount")))
            self.driver.find_element_by_id("com.example.mobilebank:id/editAmount").send_keys('5')
            print(last_step)
            last_step = 'try to go forward'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnNext")))
            time.sleep(2)
            self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
            print(last_step)
            time.sleep(20)
            last_step = 'try to check success screen'
            txt_success = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text= "FEITO!"]'))).text
            print(txt_success)
            time.sleep(1)
            print(last_step)
            btnCancel = self.driver.find_element_by_id("com.example.mobilebank:id/btnCancel")
        except NoSuchElementException as e:
            log.error("Something goes wrong wth SEPA")

        try:
            log.info("SEPA proof")
            last_step = 'selecting option proof'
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
            self.driver.save_screenshot(currentDirectory + "\\Reports\\" + filename + ".png")
        elif current_os == 'darwin':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")
        elif current_os == 'linux':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")
