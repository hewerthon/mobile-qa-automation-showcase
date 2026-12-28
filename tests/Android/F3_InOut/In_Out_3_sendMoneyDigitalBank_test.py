import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import os
import platform
import time
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from utilities.BaseClass import BaseClass
global last_step


class TestSendMoneyDigitalBank(BaseClass):
    def test_sendMoney_digitalbank(self):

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
            last_step = 'Option In&Out'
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
            print(last_step)
        except NoSuchElementException as e:
            log.error("Option sendMoney not found")

        try:
            last_step = ' try to send money to digitalbank contact'
            log.info("send money digitalbank contact")
            txt_title_for = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Para?"]'))).text
            print(txt_title_for)
            time.sleep(1)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/action_search'))).click()
            time.sleep(2)
            self.driver.find_element_by_class_name('android.widget.EditText').send_keys('013')
            print(last_step)
            def checkContact():
                try:
                    return_ok = self.driver.find_element_by_id('com.example.mobilebank:id/contactName')
                    print(return_ok)
                    return True
                except Exception as e:
                    print(e)
                    return False

            return_checkContact = checkContact()
            print(return_checkContact)

            if return_checkContact:
                last_step = 'contacts exist'
                self.driver.find_element_by_id('com.example.mobilebank:id/contactName').click()
                print(last_step)
            else:
                last_step = 'contact does not exist'
                btn_back = self.driver.find_element_by_class_name('android.widget.ImageButton').click()
                add_contact = self.driver.find_element_by_id('com.example.mobilebank:id/action_add_contact').click()
                self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextContactName').send_keys('013')
                self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextPhoneNumber').send_keys('900000013')
                WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnSaveContact")))
                self.driver.find_element_by_id('com.example.mobilebank:id/btnSaveContact').click()
                print(last_step)

            last_step = 'Insert value'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/editAmount")))
            self.driver.find_element_by_id("com.example.mobilebank:id/editAmount").send_keys('5')
            time.sleep(2)
            print(last_step)
            last_step = 'Try to go forward'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnNext")))
            self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
            time.sleep(5)
            print(last_step)
            txt_success = self.driver.find_element_by_id('com.example.mobilebank:id/textTitle').text
            print(txt_success)
            '''its just in case of contacts are displayed'''
            time.sleep(delay)
        except NoSuchElementException as e:
            log.error("Something goes wrong with send money digitalbank")

        try:
            log.info("send money proof")
            last_step = 'Send money proof'
            btnOK = self.driver.find_element_by_id("com.example.mobilebank:id/btnOk")
            self.driver.find_element_by_id("com.example.mobilebank:id/btnProof").click()
            time.sleep(5)
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.CLASS_NAME, "android.widget.TextView")))
            time.sleep(1)
            print(last_step)
        except NoSuchElementException as e:
            log.Error("Operation proof is not displayed or not available")

        self.driver.find_element_by_class_name('android.widget.ImageButton').click()
        time.sleep(1)
        btnOK.click()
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
