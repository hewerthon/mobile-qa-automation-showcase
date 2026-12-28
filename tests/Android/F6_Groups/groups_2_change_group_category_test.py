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


class TestChangeCategory(BaseClass):

    def test_change_category(self):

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
            time.sleep(10)

        except NoSuchElementException as e:
            log.error('Option GROUPS not found')

        try:
            log.info('Option select a group')
            time.sleep(1)
            title_groups = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="GRUPOS"]'))).text
            print(title_groups)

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
            log.info('Searching option edit category')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/photo')))

            listBtnEdit = self.driver.find_elements_by_id('com.example.mobilebank:id/btnEdit')
            print(len(listBtnEdit))

            time.sleep(2)
            listBtnEdit[1].click()
        except NoSuchElementException as e:
            e.msg('Option edit category not found')

        try:
            log.info('Choose category')
            title = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text= "Editar Categoria"]'))).text
            print(title)
            category = self.driver.find_element_by_id('com.example.mobilebank:id/textCurrentCategory').get_attribute('text')
            print(category)
            listCategories = self.driver.find_elements_by_id('com.example.mobilebank:id/cardView')
            print(len(listCategories))
            random.choice(listCategories).click()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID,'com.example.mobilebank:id/btnSave'))).click()
            time.sleep(3)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text= "Grupo"]')))
        except NoSuchElementException as e:
            e.msg('Not able to change category')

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