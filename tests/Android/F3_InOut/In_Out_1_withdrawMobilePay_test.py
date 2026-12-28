import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import os
import platform
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
from utilities.BaseClass import BaseClass
global last_step


class TestWithdrawMobilePay(BaseClass):

    def test_withdrawMobilePay(self):

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        log = self.getLogger()
        currentDirectory = os.getcwd()
        delay = self.delay_global()
        print(delay)

        try:
            last_step = 'try to do login'
            if WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/digit1"))):
                time.sleep(1)
                input_code()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Not able to do login')

        time.sleep(2)

        try:
            last_step = 'Go to in&Out'
            log.info("Option In&Out")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_in_out'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option In&Out not found')

        time.sleep(1)

        try:
            last_step = 'Select option to withdraw money'
            log.info("Select option Withdraw money")
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navWithdrawMoney'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Option Withdraw not found")

        time.sleep(1)

        try:
            last_step = 'Option withdraw 20 mobilepay code'
            log.info("Select option 10 and withdraw MOBILEPAY code")

            title = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text = "Levantar dinheiro"]'))).text
            print(title)
            time.sleep(1)
            option20 = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/btnAmount2'))).text
            print(option20)
            self.driver.find_element_by_id('com.example.mobilebank:id/btnAmount2').click()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Not able to do withdraw MOBILEPAY code")

        time.sleep(15)

        try:
            last_step = 'check success withdraw'
            log.info("MobilePay code")
            successCode = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/withdrawCodeTitleTextView'))).text
            print(successCode)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Something goes wrong")

        try:
            last_step = 'check if withdraw is displayed at timeline'
            log.info("MobilePay code visible in timeline")
            self.driver.find_element_by_xpath('//android.widget.ImageButton').click()
            successTimeLineCode = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, "//android.widget.TextView[@text= 'Código levantamento']"))).text
            print(successTimeLineCode)
            print(last_step)
        except NoSuchElementException as e:
            log.error("MobilePay code not visible")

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
