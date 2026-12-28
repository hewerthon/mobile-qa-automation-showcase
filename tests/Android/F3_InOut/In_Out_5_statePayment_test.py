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


class TestStatePayment(BaseClass):

    def test_statePayment(self):
        
        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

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
            last_step = 'Try to go to in&Out'
            log.info("Option In&Out")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_in_out'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option In&Out not found')

        try:
            last_step = 'Navigate to option service payments'
            log.info('Navigate to state Payments')
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/navPayments"))).click()
            print(last_step)
            last_step = 'select option state'
            option_payments = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.CLASS_NAME, "android.widget.TextView"))).text
            print(option_payments)
            self.driver.find_element_by_accessibility_id('Estado').click()
            print(last_step)
            time.sleep(1)
        except NoSuchElementException as e:
            log.error("Option state payments not Found")

        try:
            log.info("State payment")
            time.sleep(1)
            last_step = 'State reference payment'
            self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextStateReference").send_keys('000000000000001')
            time.sleep(1)
            print(last_step)
            last_step = 'state amount'
            self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextStateAmount").send_keys('5')
            time.sleep(1)
            print(last_step)
            last_step = 'try to go forward'
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/btnSubmitPayment"))).click()
            payment_done = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Podes rever este pagamento no teu Feed"]'))).text
            print(payment_done)
            print(last_step)
        except NoSuchElementException as e:
            log.error('Something goes wrong with state payment')

        try:
            last_step = 'payment proof'
            log.info("State payment proof")
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnProof"))).click()
            time.sleep(10)
            payment_proof = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text="Comprovativo de Operação"]'))).text
            print(payment_proof)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Operation proof is not displayed or not available")

        WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.CLASS_NAME, "android.widget.ImageButton"))).click()
        time.sleep(5)
        WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnOK"))).click()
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