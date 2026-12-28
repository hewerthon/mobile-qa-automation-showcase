import inspect
import logging
import os
import platform
import pytest
import unittest
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select


@pytest.mark.usefixtures("setup_reset")
class BaseClass:

    def getLogger(self):
        loggerName = inspect.stack()[1][3]
        logger = logging.getLogger(loggerName)
        # os.chdir('../')
        currentDirectory = os.getcwd()
        print("Current Dir BaseClass")
        print(currentDirectory)
        current_os = platform.system().lower()
        print(current_os)

        now = datetime.now()
        print("now =", now)
        dt_string = now.strftime("%Y-%m-%d-%H-%M-%S")
        print("date and time =", dt_string)

        if current_os == 'windows':
            fileHandler = logging.FileHandler(currentDirectory + '/Reports/logfile-' + dt_string + '.log')
        elif current_os == 'darwin':
            fileHandler = logging.FileHandler(currentDirectory + '/Reports/logfile-' + dt_string + '.log')
        elif current_os == 'linux':
            fileHandler = logging.FileHandler(currentDirectory + '/Reports/logfile-' + dt_string + '.log')
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(name)s - %(message)s")

        fileHandler.setFormatter(formatter)

        logger.addHandler(fileHandler)  # filehandler object

        logger.setLevel(logging.DEBUG)
        logger.info("\n\n")
        #logger.info("\nclass='log_error' \n")

        '''logger.debug("A debug statement is execute")
        logger.info("Information statement")
        logger.warning("Something is in warning")
        logger.error("A major error has happend")
        logger.critical("Critial issue")'''

        return logger

    def delay_global(self):
        global delay
        delay = 40
        return delay

    def verifyLinkPresence(self, text):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.LINK_TEXT, text)))

    def selectOptionByText(self, locator, text):
        sel = Select(locator)
        sel.select_by_visible_text(text)

    def wait_title_screen_by_xpath(self, xpath):
        element = WebDriverWait(self.driver, 20).until(
        EC.presence_of_element_located((By.XPATH, xpath)))

    def wait_title_screen_by_id(self, id):
        element = WebDriverWait(self.driver, 20).until(
        EC.presence_of_element_located((By.ID, id)))

'''@pytest.mark.usefixtures("test_login_android")
class LoginClass:

    def callLogin(self):
        print("call login testcase")'''

