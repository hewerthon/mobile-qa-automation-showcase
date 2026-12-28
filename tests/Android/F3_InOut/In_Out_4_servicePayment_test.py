import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import platform
from appium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
from utilities.BaseClass import BaseClass
import os
import sys
global last_step


class TestServicePayment(BaseClass):

    def test_servicePayment(self):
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
            log.info("Option In&Out")
            last_step = 'Try to go to in&Out'
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_in_out'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option In&Out not found')

        try:
            last_step = 'Navigate to option service payments'
            log.info('Navigate to service Payments')
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/navPayments"))).click()
            time.sleep(2)
            print(last_step)
            last_step = 'select option service'
            option_payments = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.CLASS_NAME, "android.widget.TextView"))).text
            print(option_payments)

            self.driver.find_element_by_accessibility_id('Serviços').click()
            time.sleep(1)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Option services not found")

        try:
            log.info('Service payment')
            last_step = 'Option service entity'
            self.driver.find_element_by_class_name('android.widget.EditText').send_keys('00001')
            #self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextServiceEntity').send_keys('00001')
            time.sleep(1)
            print(last_step)
            last_step = 'Insert option service reference'
            #self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextServiceReference").click()
            self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextServiceReference").find_element_by_class_name('android.widget.EditText').send_keys('000000003')
            print(last_step)
            time.sleep(1)
            last_step = 'Insert amount'
            self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextAmount").click()
            self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextAmount").send_keys('5')
            time.sleep(1)
            print(last_step)
            last_step = 'click in option to submit payment'
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/btnSubmitPayment"))).click()
            time.sleep(10)
            def successPayment():
                try:
                    payment_done = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Podes rever este pagamento no teu Feed"]'))).text
                    print(payment_done)
                    return True
                except Exception as e:
                    print(e)
                    errorsibs = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                        (By.XPATH, '//android.widget.TextView[@text="A operação foi rejeitada pela Sociedade Interbancária de Serviços (SIBS)"]'))).text
                    if errorsibs:
                        print(errorsibs)
                    return False

            return_success = successPayment()
            print(return_success)
            last_step = 'check payment proof'

            if return_success:
                WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnProof"))).click()
                time.sleep(10)
                payment_proof = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="Comprovativo de Operação"]'))).text
                print(payment_proof)
                print(last_step)
        except NoSuchElementException as e:
            log.error("Something goes wrong with service payment")

        WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.CLASS_NAME, "android.widget.ImageButton"))).click()
        time.sleep(2)
        WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnOK"))).click()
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