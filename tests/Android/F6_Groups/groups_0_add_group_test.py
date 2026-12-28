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


class TestAddGroup(BaseClass):

    def test_add_group(self):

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
            time.sleep(5)
        except NoSuchElementException as e:
            log.error('Option groups not found')

        time.sleep(5)

        try:
            log.info("close tutorial")

            optionCLose = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnClose')))
            if optionCLose.is_displayed():
                self.driver.find_element_by_id('com.example.mobilebank:id/btnClose').click()
            time.sleep(5)
            '''option_i_got = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnAccept')))
            if option_i_got.is_displayed():
                self.driver.find_element_by_id('com.example.mobilebank:id/btnAccept').click()'''
        except Exception as e:
            log.warning('skip tutorial')

        try:
            log.info('Option add group')
            time.sleep(1)
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/addGroupButton')))
            self.driver.find_element_by_id('com.example.mobilebank:id/addGroupButton').click()
            title_new_group = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="NOVO GRUPO"]'))).text
            print(title_new_group)
            time.sleep(1)
            listGroups = ['Family', 'Friends', 'Travel', 'Home', 'Sports', 'Gifts', 'Transport']
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextName').send_keys('Group auto '+ random.choice(listGroups))
            time.sleep(2)
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext'))).click()
        except NoSuchElementException as e:
            log.error('Not able add contact')

        try:
            log.info('Choose category')
            title_category = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="CATEGORIA DO GRUPO"]'))).text
            print(title_category)
            self.driver.find_element_by_id('com.example.mobilebank:id/container').click()
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext'))).click()
        except NoSuchElementException:
            log.error('Not able to choose category')

        try:
            log.info('Add members')
            title_add_members = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="ADICIONAR MEMBROS"]'))).text
            print(title_add_members)
            self.driver.find_element_by_id('com.example.mobilebank:id/checkbox').click()
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext'))).click()
        except NoSuchElementException:
            log.error('Not able to add members')

        try:
            log.info('Group created')
            title_success_members = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="GRUPO CRIADO"]'))).text
            print(title_success_members)
            group_name = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/textGroupName'))).text
            print(group_name)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnOk').click()
        except NoSuchElementException:
            log.error('Something goes wrong')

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
