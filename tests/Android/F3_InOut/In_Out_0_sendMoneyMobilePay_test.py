import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import os
import platform
import time
from bs4 import BeautifulSoup
from urllib.request import urlopen
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from utilities.BaseClass_Reset import BaseClass
global last_step


class TestSendMoneyMOBILEPAY(BaseClass):

    def test_sendMoney_mobilepay(self):

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)
        delay = self.delay_global()
        print(delay)

        try:
            last_step = 'Check if option to input code is present'
            log.info('code is displayed again')
            code_is_show = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/digit1')))
            if code_is_show.is_displayed():
                input_code()
            print(last_step)
        except Exception as e:
            log.info('2nd time code is not displayed')

        try:
            log.info("Option In&Out")
            last_step = 'Go to in&Out'
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_in_out'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option In&Out not found')

        try:
            last_step = 'navigate fo send money'
            log.info('Navigate to option send money')
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/navSendMoney"))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Option sendMoney not found")

        '''its just in case of contacts are displayed'''

        '''def syncContacts():
            try:
                sync_contacts = self.driver.find_element_by_id('com.example.mobilebank:id/btnRequest')
                print(sync_contacts)
                return True

            except Exception as e:
                print(e)
                return False


        time.sleep(delay)
        return_sync_contacts = syncContacts()
        print(return_sync_contacts)

        if return_sync_contacts:
            self.driver.find_element_by_id('com.example.mobilebank:id/btnRequest').click()
            allow = self.driver.find_element_by_xpath('//android.widget.Button[@text="PERMITIR"]')
            if allow.is_displayed():
                allow.click()'''
        try:
            last_step = 'select a MOBILEPAY contact to send money'
            log.info("search send money MOBILEPAY contact")
            txt_title_for = self.driver.find_element_by_xpath('//android.widget.TextView[@text="Para?"]').text
            print(txt_title_for)
            time.sleep(1)
            self.driver.find_element_by_id('com.example.mobilebank:id/action_search').click()
            self.driver.find_element_by_class_name('android.widget.EditText').send_keys('900000004')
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
            last_step = 'check if contact exist'
            if return_checkContact:
                self.driver.find_element_by_id('com.example.mobilebank:id/contactName').click()
                print(last_step)
            else:
                last_step = 'Added contact that does not exist'
                btn_back = self.driver.find_element_by_class_name('android.widget.ImageButton').click()
                add_contact = self.driver.find_element_by_id('com.example.mobilebank:id/action_add_contact').click()
                self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextContactName').send_keys('004')
                self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextPhoneNumber').send_keys('900000004')
                WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnSaveContact")))
                self.driver.find_element_by_id('com.example.mobilebank:id/btnSaveContact').click()
                print(last_step)
        except NoSuchElementException as e:
            log.error("Not able to search contact")

        try:
            log.info("Try send money mobilepay contact")
            last_step = 'insert amount'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/editAmount")))
            self.driver.find_element_by_id("com.example.mobilebank:id/editAmount").send_keys('5')
            print(last_step)
            last_step = 'try to go forward '
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnNext")))
            self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
            print(last_step)
            time.sleep(20)
            last_step = 'try to check if success screen appeard'
            txt_success = self.driver.find_element_by_id('com.example.mobilebank:id/textTitle').text
            print(txt_success)
            btnOK = self.driver.find_element_by_id("com.example.mobilebank:id/btnOk")
            print(last_step)
        except NoSuchElementException as e:
            log.error("Not able to make send money")
        try:
            log.info("Option proof")
            last_step = 'Check send money proof'
            self.driver.find_element_by_id("com.example.mobilebank:id/btnProof").click()
            time.sleep(15)
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.CLASS_NAME, "android.widget.TextView")))
            time.sleep(1)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Operation proof is not displayed or not available")
        self.driver.find_element_by_class_name('android.widget.ImageButton').click()
        time.sleep(1)
        btnOK.click()
        self.driver.close_app()
        log.info("Process ended")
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
