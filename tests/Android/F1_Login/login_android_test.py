# -*- coding: utf-8 -*-
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))
from utilities.env_config import get_env

import base64
import os
import platform
import time
import pytest
from appium import webdriver
from appium.webdriver.common.touch_action import TouchAction
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from bs4 import BeautifulSoup
from urllib.request import urlopen
from utilities.BaseClass_Reset import BaseClass
from selenium.common.exceptions import NoSuchElementException


@pytest.mark.usefixtures("setup_reset")
class TestLoginAndroid(BaseClass):

    # @pytest.fixture(scope="class")
    @pytest.mark.run(order=1)
    def test_login_android(self):
        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        def login_did():
            try:
                log.info("Check title welcome is displayed")
                WebDriverWait(self.driver, delay).until(
                    EC.presence_of_element_located((By.ID, "com.example.mobilebank:id/textTitle")))
                txt_title_welcome = self.driver.find_element_by_id("com.example.mobilebank:id/textTitle").text
                print(txt_title_welcome)
                txt_subtitle_welcome = self.driver.find_element_by_id("com.example.mobilebank:id/textSubtitle").text
                print(txt_subtitle_welcome)
                txt_country = self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").text
                print("Country code " + txt_country)

                if txt_country != "PT +351":
                    self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextCountry").click()
                    WebDriverWait(self.driver, delay).until(
                        EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/search_src_text')))
                    self.driver.find_element_by_id('com.example.mobilebank:id/search_src_text').send_keys('Portugal')
                    time.sleep(3)
                    self.driver.find_element_by_xpath("//android.widget.TextView[@text='Portugal']").click()
                time.sleep(3)
                WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(
                    (By.ID, "com.example.mobilebank:id/inputEditTextPhoneNumber")))
                self.driver.find_element_by_id("com.example.mobilebank:id/inputEditTextPhoneNumber").send_keys("900000011")
                self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
            except NoSuchElementException as e:
                raise Exception('Input telemovel not happened')
                log.error("Jump input telemovel")
            time.sleep(delay)

        log = self.getLogger()
        currentDirectory = os.getcwd()
        print(currentDirectory)
        delay = self.delay_global()
        print(delay)

        log.info("Try to navigate until login page")

        try:
            WebDriverWait(self.driver, delay).until(
                EC.element_to_be_clickable((By.ID, "com.example.mobilebank:id/btnNext")))
            self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
            self.driver.find_element_by_id("com.example.mobilebank:id/btnNext").click()
            self.driver.find_element_by_id("com.example.mobilebank:id/btnStart").click()
        except Exception as e:
            log.error('Banners not happened')
            raise Exception('Banners not happened')

        login_did()

        try:
            WebDriverWait(self.driver, delay).until(EC.presence_of_element_located(
                (By.XPATH, '//android.widget.TextView[@text="VERIFICAR N.º"]')))
            txt_title_sms = self.driver.find_element_by_id("com.example.mobilebank:id/title").text
            print(txt_title_sms)
            txt_subtitle_sms = self.driver.find_element_by_id("com.example.mobilebank:id/message").text
            print(txt_subtitle_sms)

            def get_sms():
                code = ""
                URL = "https://verification.examplebank.example/Sms"
                with urlopen(URL) as html_doc:
                    text_html = html_doc.read()
                    # print(text_html)
                    soup = BeautifulSoup(text_html, "html.parser")
                    for sms in soup.select("tr:nth-child(1) td:nth-child(2)"):
                        code = sms.text.strip()
                        # print(code)
                return code

            code = get_sms()
            self.driver.find_element_by_class_name("android.widget.EditText").send_keys(code)
        except Exception as e:
            print('Input sms code not happened')
            log.error("Input sms code not happened")

        try:
            WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/error")))
            btn_resend = self.driver.find_element_by_id("com.example.mobilebank:id/btnResend").click()
            time.sleep(3)
            code = get_sms()
            self.driver.find_element_by_class_name("android.widget.EditText").send_keys(code)
        except Exception as e:
            log.info("SMS code is correct")

        log.info("Access app")
        if WebDriverWait(self.driver, delay).until(EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/title"))):
            txt_title_def_code = self.driver.find_element_by_id("com.example.mobilebank:id/title").text
            print(txt_title_def_code)
        time.sleep(1)
        input_code()
        time.sleep(1)

        def check_passcode_screen():
            try:
                log.info('code is displayed again')
                code_is_show = WebDriverWait(self.driver, 10).until(
                    EC.visibility_of_element_located((By.ID, 'com.example.mobilebank:id/digit1')))
                if code_is_show.is_displayed():
                    time.sleep(5)
                    input_code()
                    time.sleep(3)
            except Exception as e:
                log.info('2nd time code is not displayed')

        check_passcode_screen()

        try:
            log.info('Login success')
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/textTitle")))
            txt_title_new_device = self.driver.find_element_by_id("com.example.mobilebank:id/textTitle").text
            print(txt_title_new_device)

            txt_body_new_device = self.driver.find_element_by_id("com.example.mobilebank:id/textMessage").text
            print(txt_body_new_device)
            self.driver.find_element_by_id("com.example.mobilebank:id/btnContinue").click()
            time.sleep(2)
        except NoSuchElementException as e:
            raise Exception('Not able to do login')
            log.error("Not able to do login")

        check_passcode_screen()

        try:
            log.info("Skip tutorial")
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/btnClose")))
            self.driver.find_element_by_id("com.example.mobilebank:id/btnClose").click()
            WebDriverWait(self.driver, delay).until(
                EC.visibility_of_element_located((By.ID, "com.example.mobilebank:id/navigation_dashboard")))
        except NoSuchElementException as e:
            log.warning("Jump tutorial screen")
            print("Jump tutorial screen")
        self.driver.close_app()
        ts = time.strftime("%Y_%m_%d_%H_%M_%S")
        # activity_name = self.driver.current_activity
        filename = ts
        time.sleep(3)
        current_os = platform.system().lower()
        if current_os == 'windows':
            self.driver.save_screenshot(currentDirectory + "\\Reports\\" + ts + ".png")
        elif current_os == 'darwin':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")
        elif current_os == 'linux':
            self.driver.save_screenshot(currentDirectory + "/Reports/" + ts + ".png")