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
from utilities.BaseClass import BaseClass
global last_step


class TestSplitBillTimeline(BaseClass):
    def test_split_bill_timeline(self):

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
            last_step = 'try to go to in & out'
            log.info("Option In&Out")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navigation_in_out'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option In&Out not found')

        time.sleep(2)

        try:
            last_step = 'try to scroll page to split bill option'
            log.info("Scroll to option Split bill")
            '''(new TouchAction(driver))
                .press({x: 509, y: 446})
                .moveTo({x: 517: y: 1610})
                .release()
                .perform()
  '''
            scroll = TouchAction(self.driver)
            scroll.press(x=509, y=446).move_to(x=518, y=1610).release().perform()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Scroll failed")

        time.sleep(2)

        try:
            last_step = 'selecting option split bill'
            log.info("Option Split bill")
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, 'com.example.mobilebank:id/navSplitBill'))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error('Option Split bill not found')

        time.sleep(2)
        log.info("Allow contacts")

        def syncContacts():
            try:
                sync_contacts = self.driver.find_element_by_id('com.example.mobilebank:id/btnRequest')
                print(sync_contacts)
                return True
            except Exception as e:
                print(e)
                return False

            return_sync_contacts = syncContacts()
            print(return_sync_contacts)

            if return_sync_contacts:
                self.driver.find_element_by_id('com.example.mobilebank:id/btnRequest').click()
                allow = self.driver.find_element_by_xpath('//android.widget.Button[@text="PERMITIR"]')
                if allow.is_displayed():
                    allow.click()

        try:
            log.info("select transaction")
            last_step = 'try to select transaction'
            titleSelectTransaction = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, "//android.widget.TextView[@text='Selecionar uma transação']"))).text
            print(titleSelectTransaction)
            self.driver.find_element_by_id('com.example.mobilebank:id/navExistingTransaction').click()
            time.sleep(2)
            log.info("search movements")
            search = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/search_src_text'))).text
            print(search)
            time.sleep(1)

            def empty():
                try:
                    emptyList = self.driver.find_element_by_id('com.example.mobilebank:id/textEmpty').text
                    print(emptyList)
                    return True
                except Exception as e:
                    print(e)
                    return False

            return_empty_list = empty()
            print(return_empty_list)

            if return_empty_list:
                log.error("Movements not listed")
            else:
                self.driver.find_element_by_id('com.example.mobilebank:id/content').click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Something goes wrong.Not able to select transaction")

        try:
            log.info("edit value")
            last_step = 'try to go forward'
            title = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, "//android.widget.TextView[@text='Dividir conta']"))).text
            print(title)
            time.sleep(1)
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnNext"))).click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Something goes wrong. Not able to navigate to select contacts")

        try:
            log.info("select contacts")
            last_step = 'searching contacts to split bill'
            txt_title_share_with = WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Dividir conta com…"]'))).text
            print(txt_title_share_with)
            time.sleep(1)
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/action_search'))).click()
            time.sleep(2)
            self.driver.find_element_by_class_name('android.widget.EditText').send_keys('009')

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
            print(last_step)

            if return_checkContact:
                last_step = 'contact found'
                self.driver.find_element_by_id('com.example.mobilebank:id/contactName').click()
                print(last_step)
            else:
                last_step = 'contact not found'
                self.driver.find_element_by_class_name('android.widget.ImageButton').click()
                self.driver.find_element_by_id('com.example.mobilebank:id/action_add_contact').click()
                print(last_step)
                last_step = 'adding contact'
                self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextContactName').send_keys('009')
                txt_country = self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").text
                print("Country code " + txt_country)
                if txt_country != "PT +351":
                    self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").click()
                    WebDriverWait(self.driver, delay).until(
                        EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/search_src_text')))
                    self.driver.find_element_by_id('com.example.mobilebank:id/search_src_text').send_keys('Portugal')
                    time.sleep(2)
                    self.driver.find_element_by_xpath("//android.widget.TextView[@text='Portugal']").click()
                self.driver.find_element_by_id('com.example.mobilebank:id/inputEditTextPhoneNumber').send_keys('900000009')
                WebDriverWait(self.driver, delay).until(
                    EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnSaveContact")))
                self.driver.find_element_by_id('com.example.mobilebank:id/btnSaveContact').click()
                print(last_step)

            last_step = 'try to go forward'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnNext"))).click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Error sync contacts")

        try:
            log.info("check division")
            last_step = 'Try to divide including me'
            putMeOn = WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="Incluir-me"]'))).text
            print(putMeOn)
            print(last_step)
            last_step = 'try to go forward'
            WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnNext"))).click()
            time.sleep(2)
            print(last_step)
        except NoSuchElementException as e:
            log.error("Not able to check division")

        try:
            log.info("Success")
            last_step = 'try to check success screen'
            successMessage = WebDriverWait(self.driver, delay).until(
            EC.visibility_of_element_located((By.XPATH, '//android.widget.TextView[@text="PAGA O QUE DEVES"]'))).text
            print(successMessage)
            self.driver.find_element_by_id("com.example.mobilebank:id/btnOk").click()
            print(last_step)
        except NoSuchElementException as e:
            log.error("Success screen not able")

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
