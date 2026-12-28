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


class TestLogout(BaseClass):

    '''def test_do_login(self):
        testCaseLogin.driver = self.driver
        testCaseLogin.test_login_android()'''

    def test_logout(self):

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        time.sleep(10)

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
            last_step = 'Try to go to settings'
            log.info("Option settings")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_settings'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option settings not found')

        time.sleep(2)

        try:
            last_step = 'Try to do scroll until option logout'
            log.info("Scroll to logout")
            scroll = TouchAction(self.driver)
            scroll.long_press(x=501, y=1601).move_to(x=555, y=804).release().perform()
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(2)

        try:
            last_step = 'Option to do logout'
            log.info("Option logout")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnLogout'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option logout not found')

        time.sleep(2)

        try:
            last_step = 'CHeck if welcome screen is appear'
            log.info("Check welcome page")
            welcomeTitle = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text= "BEM-VINDO!"]'))).text
            print(welcomeTitle)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(2)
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