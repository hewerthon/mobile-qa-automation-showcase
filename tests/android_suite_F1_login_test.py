import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utilities.env_config import get_env

import unittest
from datetime import time
from tests.Android.F1_Login.login_android_test import TestLoginAndroid


class SuitAndroid(unittest.TestSuite):

    def setUp(self):
        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        #time.sleep(20)
        #input_code()


def run_test():
    testSuite = unittest.TestSuite()
    testSuite.addTest(TestLoginAndroid('login_android_test'))

    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())
