import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utilities.env_config import get_env

from datetime import time
import unittest
from tests.Android.F2_Onboarding.onboarding_1_test import Test_01_Onboarding_android
from tests.Android.F2_Onboarding.onboarding_2_foreign_test import Test_02_onboarding_foreign
from tests.Android.F2_Onboarding.onboarding_3_blacklist_test import Test_03_onboarding_blackList


class SuitAndroid(unittest.TestSuite):

    def setUp(self):
        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        time.sleep(20)
        #input_code()


def run_test():
    testSuite = unittest.TestSuite()
    testSuite.addTest(Test_01_Onboarding_android('onboarding_1_test'))
    testSuite.addTest(Test_02_onboarding_foreign('onboarding_2_foreign_test'))
    testSuite.addTest(Test_03_onboarding_blackList('onboarding_3_blacklist_test'))

    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())
