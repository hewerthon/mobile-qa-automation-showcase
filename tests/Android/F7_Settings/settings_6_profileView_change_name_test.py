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
import random
#from tests.Android.F1_Login.login_android_test import TestLoginAndroid
from utilities.BaseClass import BaseClass
global last_step
#testCaseLogin = TestLoginAndroid()


class TestProfileViewChangeName(BaseClass):

    '''def test_do_login(self):
        testCaseLogin.driver = self.driver
        testCaseLogin.test_login_android()'''

    def test_profile_view_change_name(self):

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        time.sleep(10)
        number = random.randrange(1000, 9999, 4)
        log = self.getLogger()
        currentDirectory = os.getcwd()
        delay = self.delay_global()
        print(delay)

        try:
            last_step = 'Try to do login'
            if WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/digit1"))):
                time.sleep(1)
                input_code()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Not able to do login')

        time.sleep(2)

        try:
            last_step = 'option settings'
            log.info("Option settings")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_settings'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option settings not found')
        time.sleep(2)

        try:
            last_step = 'select option profile view'
            log.info("Option Profile view")
            optionProfileView = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnViewProfile"))).text
            print(optionProfileView)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnViewProfile').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            last_step = 'Search option to edit nickname'
            log.info('Find option to edit nickname')
            time.sleep(2)
            optionTitleProfile = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, "//android.widget.TextView[@text = 'Perfil']"))).text
            print(optionTitleProfile)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnEdit')))
            btnEdit = self.driver.find_elements_by_id('com.example.mobilebank:id/btnEdit')
            btnEdit[0].click()
            print(last_step)
            time.sleep(2)
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            log.info('edit nickname')
            last_step = 'Changing nickname'
            TitleChangeNickname = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, "//android.widget.TextView[@text = 'Nome de utilizador']"))).text
            print(TitleChangeNickname)
            nickname = "Auto Test " + str(number)
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextNickname').send_keys(nickname)
            time.sleep(2)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnSaveNickname').click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            last_step = 'Check if nickname was updated'
            log.info('Find option to edit nickname')
            optionTitleProfile = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, "//android.widget.TextView[@text = 'Perfil']"))).text
            print(optionTitleProfile)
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