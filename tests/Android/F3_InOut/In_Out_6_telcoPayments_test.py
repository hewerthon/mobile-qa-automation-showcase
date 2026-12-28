import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import os
import platform
from appium.webdriver.common.touch_action import TouchAction
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
from utilities.BaseClass import BaseClass
global last_step


class TestMobilePayments(BaseClass):


    def test_MobilePayment(self):

        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        log = self.getLogger()
        currentDirectory = os.getcwd()
        scroll = TouchAction(self.driver)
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
            last_step = 'Go to option in & out'
            log.info("Option In&Out")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_in_out'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option In&Out not found')

        try:
            last_step = 'select option telco payments'
            log.info('Navigate to telco Payments')
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/navPayments"))).click()
            option_payments = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.CLASS_NAME, "android.widget.TextView"))).text
            print(option_payments)
            self.driver.find_element_by_accessibility_id('Telcos').click()
            time.sleep(1)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Option telco payments not Found")

        def optionPayments():
            try:
                last_step = 'In case of existence any payments, try to skip this information and input new values'
                option_suggested = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'com.example.mobilebank:id/textHeaderSuggested')))
                if option_suggested.is_displayed():
                    scroll.long_press(x=450, y=1551).move_to(x=475, y=748).release().perform()
                print(last_step)
            except Exception as e:
                log.info('Option suggested not displayed')

        optionPayments()

        try:
            last_step = 'selection option vodafone'
            log.info('Payment vodafone without NIF')
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/providerSpinner"))).click()
            time.sleep(1)
            scroll.press(x=445, y=1647).move_to(x=479, y=832).release().perform()
            self.driver.find_element_by_xpath('//android.widget.TextView[@text="Vodafone"]').click()
            time.sleep(5)
            print(last_step)
            last_step = 'insert value'
            self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextMobileAmount").send_keys('12')
            time.sleep(1)
            print(last_step)
            self.driver.hide_keyboard()
            last_step = 'Inserting payment reference'
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/inputEditTextMobilePaymentReference"))).click()
            self.driver.find_element_by_id(
                "com.example.mobilebank:id/inputEditTextMobilePaymentReference").send_keys(
                '900000002')
            print(last_step)
            time.sleep(1)
            last_step = 'Try to go forward'
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/btnSubmitPayment"))).click()
            time.sleep(15)
            print(last_step)
            last_step = 'Check success screen'
            payment_done = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text="Podes rever este pagamento no teu Feed"]'))).text
            print(payment_done)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Something goes wrong with vodafone payment")

        try:
            last_step = 'Check operation proof'
            log.info("Operation proof")
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnProof"))).click()
            time.sleep(5)
            payment_proof = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text="Comprovativo de Operação"]'))).text
            print(payment_proof)
            time.sleep(5)
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.CLASS_NAME, "android.widget.ImageButton"))).click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Operation proof is not displayed or not available")

        WebDriverWait(self.driver, delay).until(
            EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnOK"))).click()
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