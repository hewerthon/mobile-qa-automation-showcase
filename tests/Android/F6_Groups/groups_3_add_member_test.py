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


class TestAddMember(BaseClass):

    def test_add_member(self):

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        time.sleep(10)

        log = self.getLogger()
        currentDirectory = os.getcwd()
        delay = self.delay_global()
        print(delay)

        try:
            if WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/digit1"))):
                time.sleep(1)
                input_code()
        except NoSuchElementException as e:
            log.error('Not able to do login')

        time.sleep(2)

        try:
            log.info("Option Groups")
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.CLASS_NAME, 'android.widget.ImageButton'))).click()
            time.sleep(15)
        except NoSuchElementException as e:
            log.error('Option GROUPS not found')

        try:
            log.info('Option select a group')
            time.sleep(5)
            title_groups = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="GRUPOS"]'))).text
            print(title_groups)
            time.sleep(5)
            countGroups = self.driver.find_elements_by_id('com.example.mobilebank:id/content')
            print(len(countGroups))
            countGroups[len(countGroups)-1].click()
            time.sleep(2)
        except NoSuchElementException as e:
            log.error('Not able add contact')

        try:
            log.info('Searching option to edit')

            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/action_edit'))).click()
            time.sleep(2)
        except NoSuchElementException as e:
            e.msg('Option edit not found')

        try:
            log.info('Searching option add member')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.LinearLayout[@clickable="true"]'))).click()
        except NoSuchElementException as e:
            e.msg('Option add member not found')

        try:
            log.info('Option search members')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/action_search'))).click()
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/search_src_text'))).send_keys('012')
            time.sleep(2)
            result = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.view.ViewGroup[@clickable="true"]')))

            if result.is_displayed():
                self.driver.find_element_by_xpath('//android.view.ViewGroup[@clickable="true"]').click()
            else:
                self.driver.find_element_by_class_name('android.widget.ImageButton').click()
                time.sleep(2)
                WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/action_add_contact'))).click()
                time.sleep(2)
                addContTitle = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text = "ADICIONAR CONTACTO"]'))).text
                print(addContTitle)
                self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextContactName').send_keys('012')
                txt_country = self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").text
                print("Country code " + txt_country)
                if txt_country != "PT +351":
                    self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").click()
                    WebDriverWait(self.driver, delay).until(
                        EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/search_src_text')))
                    self.driver.find_element_by_id('com.example.mobilebank:id/search_src_text').send_keys('Portugal')
                    time.sleep(2)
                    self.driver.find_element_by_xpath("//android.widget.TextView[@text='Portugal']").click()
                self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextPhoneNumber').send_keys('900000012')
                WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnSaveContact")))
                self.driver.find_element_by_id('com.example.mobilebank:id/btnSaveContact').click()
                time.sleep(2)
        except NoSuchElementException as e:
            log.error('Not able to add contact')

        try:
            log.info('Option save member')

            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnSave'))).click()
            time.sleep(1)
            contAdded=WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="500"]'))).text
            print(contAdded)
        except NoSuchElementException as e:
            log.error('Option add contact not found')

        log.info('Process ended')

        self.driver.close_app()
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
