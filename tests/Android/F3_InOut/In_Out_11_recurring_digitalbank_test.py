import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import os
import time
import platform
from appium.webdriver import webdriver
from appium.webdriver.common.touch_action import TouchAction
from bs4 import element
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from tests.Android.F1_Login.login_android_test import TestLoginAndroid
from utilities.BaseClass import BaseClass
testCaseLogin = TestLoginAndroid()
global last_step


class TestRecurringDigitalBank(BaseClass):

    '''def test_do_login(self):
        testCaseLogin.driver = self.driver
        testCaseLogin.test_login_android()'''

    def test_recurring_digitalbank(self):


        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        time.sleep(10)

        log = self.getLogger()
        currentDirectory = os.getcwd()
        delay = self.delay_global()
        print(delay)

        try:
            last_step = 'try to do login'
            if WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/digit1"))):
                time.sleep(1)
                input_code()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Not able to do login')

        time.sleep(2)

        try:
            last_step = 'go to option in & out'
            log.info("Option In&Out")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_in_out'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option In&Out not found')

        time.sleep(2)

        try:
            last_step = 'go to option recurrency transfer'
            log.info("Scroll to recurrency transfer")
            element_to = self.driver.find_element_by_id('com.example.mobilebank:id/navSendMoney')
            element_from = self.driver.find_element_by_id('com.example.mobilebank:id/navSplitBill')
            self.driver.scroll(element_from, element_to)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(2)

        try:
            log.info("Option Recurrency transfer")
            last_step = 'selecting option to add transfer'
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navScheduledPayments'))).click()
            title = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//	android.widget.TextView[@text="Transferências recorrentes"]'))).text
            print(title)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/action_add'))).click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(2)

        def syncContacts():
            try:
                log.info('Syncronize contacts')
                titleSync = self.driver.find_element_by_xpath('//android.widget.TextView[@text="SINCRONIZAR OS CONTACTOS"]').text
                print(titleSync)
                sync_contacts = self.driver.find_element_by_xpath('//android.widget.Button[@text="PERMITIR ACESSO"]')
                print(sync_contacts)
                return True

            except Exception as e:
                print(e)
                return False

        return_sync_contacts = syncContacts()
        print(return_sync_contacts)

        if return_sync_contacts:
            self.driver.find_element_by_xpath('//android.widget.Button[@text="PERMITIR ACESSO"]').click()
            time.sleep(2)
            allow = WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.XPATH, '//android.widget.Button[@text="Permitir"]')))
            if allow.is_displayed():
                allow.click()
        try:
            log.info('Search contact')
            last_step = 'searching contacts'
            titleFor = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//android.widget.TextView[@text="Para?"]'))).text
            print(titleFor)
            print(last_step)
        except NoSuchElementException as e:
            log.error('Contact not found')
            log.error(e.msg)

        def checkContact():
            try:
                return_ok = self.driver.find_element_by_id('com.example.mobilebank:id/contactName')
                print(return_ok)
                return True

            except Exception as e:
                print(e)
                return False

        return_checkContact = checkContact()
        print(return_checkContact)

        if return_checkContact:
            last_step = 'contact exist'
            self.driver.find_element_by_id('com.example.mobilebank:id/contactName').click()
            print(last_step)
        else:
            last_step = 'contact doesnt exist'
            print(last_step)
            last_step = 'adding contact'
            add_contact = self.driver.find_element_by_id('com.example.mobilebank:id/action_add_contact').click()
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextContactName').send_keys('013')
            self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextPhoneNumber').send_keys('900000013')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnSaveContact")))
            self.driver.find_element_by_id('com.example.mobilebank:id/btnSaveContact').click()
            print(last_step)

        time.sleep(2)

        try:
            log.info('Set value recurring')
            last_step = 'set amount and try to go forward'
            contactName = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                    (By.ID, 'com.example.mobilebank:id/textContactName'))).text
            print(contactName)
            self.driver.find_element_by_id('com.example.mobilebank:id/editAmount').send_keys('10')
            time.sleep(1)
            self.driver.find_element_by_id('com.example.mobilebank:id/viewEditNote').send_keys('Auto Recurring digitalbank')
            time.sleep(1)
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/btnNext'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(2)

        try:
            log.info("select first payment")
            last_step = 'selecting date for first payment and go forward'
            firstPayTitle = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
            (By.XPATH, '//android.widget.TextView[@text="Escolhe a data do primeiro pagamento"]'))).text
            print(firstPayTitle)
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.XPATH, '//android.widget.CheckedTextView[@enabled ="true"]'))).click()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/nextButton'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(1)

        try:
            log.info('select periodicity')
            last_step = 'selected daily period and go forward'
            periodTitle= WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
            (By.XPATH, '//android.widget.TextView[@text="QUAL A PERIODICIDADE?"]'))).text
            print(periodTitle)
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/dailyRadioButton'))).click()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/nextButton'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(1)

        try:
            log.info('until...')
            last_step = 'until unlimited date selected and go forward'
            untilTitle= WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
            (By.XPATH, '//android.widget.TextView[@text="ATÉ…"]'))).text
            print(untilTitle)
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/unlimitedRadioButton'))).click()
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/nextButton'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(1)

        try:
            last_step = 'confirm passcode action'
            log.info('Passcode action')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/digit1")))
            time.sleep(2)
            input_code()
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            log.info('Success screen')
            last_step = 'try to check success screen'
            time.sleep(5)
            successAction = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text="BOA!"]'))).text
            print(successAction)
            successMsgAction = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text="Podes alterar este pedido nos teus pagamentos recorrentes"]'))).text
            print(successMsgAction)
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/okButton'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            log.info("Select recurrency at list to edit")
            last_step = 'check recurrency created at list'
            title = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//	android.widget.TextView[@text="Transferências recorrentes"]'))).text
            print(title)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/content'))).click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            log.info("Contact selected at list to edit amount")
            last_step = 'selection recurrency to edit'
            contactSelected = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/textName'))).text
            print(contactSelected)
            optionAmount = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/textNumber'))).text
            print(optionAmount)

            btnEdit = self.driver.find_elements_by_xpath('//android.widget.ImageButton[@resource-id="com.example.mobilebank:id/btnEdit"]')
            btnEdit[0].click()
            time.sleep(2)
            print(last_step)
            last_step = 'updating amount'
            titleAmount = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Montante"]'))).text
            print(titleAmount)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/editAmount'))).send_keys('2')
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/btnOk'))).click()
            contactSelected = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/textName'))).text
            print(contactSelected)
            print(last_step)
        except NoSuchElementException as e:
            log.error(e.msg)

        time.sleep(2)

        try:
            log.info("Contact selected at list to edit Limit date")
            last_step = 'editing transaction date limit'
            contactSelected = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/textName'))).text
            print(contactSelected)
            print(last_step)
            optionAmount = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/textNumber'))).text
            print(optionAmount)
            btnEdit = self.driver.find_elements_by_xpath('//android.widget.ImageButton[@resource-id="com.example.mobilebank:id/btnEdit"]')
            btnEdit[1].click()
            last_step = 'changing limit for after x transctions'
            titleLimit = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text= "Data Limite"]'))).text
            print(titleLimit)
            self.driver.find_element_by_id('com.example.mobilebank:id/afterXTransactionsRadioButton').click()
            print(last_step)
            last_step = 'edit moviments '
            movNumbers = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/inputEditTextTransactionsCount'))).send_keys('2')
            print(movNumbers)
            print(last_step)
            WebDriverWait(self.driver, delay).until(EC.element_to_be_clickable(
                (By.ID, 'com.example.mobilebank:id/btnOk'))).click()
        except NoSuchElementException as e:
            log.error(e.msg)

        try:
            log.info("Delete recurring")
            last_step = 'deleting recurring created'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located(
                (By.ID, 'com.example.mobilebank:id/btnDelete'))).click()
            title = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//	android.widget.TextView[@text="Transferências recorrentes"]'))).text
            print(title)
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

