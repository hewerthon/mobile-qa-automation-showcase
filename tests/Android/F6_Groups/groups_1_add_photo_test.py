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


class TestChangePhoto(BaseClass):

    def test_change_photo(self):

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
            time.sleep(1)
        except NoSuchElementException as e:
            log.error('Option GROUPS not found')

        time.sleep(1)

        try:
            log.info('Option select a group')
            time.sleep(1)
            title_groups = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="GRUPOS"]'))).text
            print(title_groups)

            countGroups = self.driver.find_elements_by_id('com.example.mobilebank:id/content')
            print(len(countGroups))
            countGroups[len(countGroups) - 1].click()
            time.sleep(2)
        except NoSuchElementException as e:
            log.error('Not able add contact')

        time.sleep(2)

        try:
            log.info('tutorial edit group')
            option_next_step1 = self.driver.find_element_by_id("com.example.mobilebank:id/btnStep1Next").is_displayed()
            option_expense_step2 = self.driver.find_element_by_id("com.example.mobilebank:id/btnRemainingStepsNext").is_diplayed()
            option_accept = self.driver.find_element_by_id("com.example.mobilebank:id/btnRemainingStepsAccept").is_displayed()

            if option_next_step1:
                self.driver.find_element_by_id("com.example.mobilebank:id/btnStep1Next").click()
                time.sleep(2)
            if option_expense_step2:
                self.driver.find_element_by_id("com.example.mobilebank:id/btnRemainingStepsNext").click()
                time.sleep(2)
            if option_accept:
                self.driver.find_element_by_id("com.example.mobilebank:id/btnRemainingStepsAccept").click()
                time.sleep(2)
        except Exception as e:
            log.warning('skip tutorial')

        try:
            log.info('Searching option to edit')
            time.sleep(2)
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/action_edit'))).click()
            time.sleep(2)
        except NoSuchElementException as e:
            e.msg('Option edit not found')

        try:
            log.info('Adding photo')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/photo'))).click()
        except NoSuchElementException as e:
            e.msg('Not able to add photo')

        try:
            log.info('Allow camera')

            option_allow_video = self.driver.find_element_by_id('com.android.permissioncontroller:id/permission_allow_button').is_displayed()
            if option_allow_video:
                self.driver.find_element_by_id('com.android.permissioncontroller:id/permission_allow_button').click()
            time.sleep(2)
        except Exception as e:
            log.warning('Skip allow camera')

        try:
            log.info('Allow Screen camera')
            title_allow_screen = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH,
                                                  '//android.widget.TextView[@text= "Visualização de ecrã inteiro"]'))).text
            print(title_allow_screen)
            time.sleep(2)
            option_ok = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, "android:id/ok")))
            if option_ok.is_displayed():
                self.driver.find_element_by_id("android:id/ok").click()
                time.sleep(2)
        except Exception as e:
            log.warning('Not able to allow camera')

        try:
            log.info('Take photo')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnTakePicture'))).click()
            time.sleep(2)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnSaveImage'))).click()
            time.sleep(2)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/imagePhoto')))
        except NoSuchElementException as e:
            e.msg('Not able to take photo')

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
