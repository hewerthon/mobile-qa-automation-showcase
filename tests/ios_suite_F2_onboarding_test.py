import unittest
from tests.iOS.F2_Onboarding.Onboarding_01_test import Test_01_Onboarding
'''from tests.iOS.F2_Onboarding.Onboarding_02_foreign_test import Test_02_Onboarding_foreign'''
from tests.iOS.F2_Onboarding.Onboarding_03_blacklist_test import Test_03_Onboarding_blacklist


class SuitAndroid(unittest.TestSuite):
    '''
    def setUp(self):
        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="' + pin_digit + '"]').click()
        time.sleep(20)
        input_code()
    '''


def run_test():
    testSuite = unittest.TestSuite()
    testSuite.addTest(Test_01_Onboarding('Onboarding_01_test'))
    '''testSuite.addTest(Test_02_Onboarding_foreign('Onboarding_02_foreign_test'))'''
    testSuite.addTest(Test_03_Onboarding_blacklist('Onboarding_03_blacklist_test'))
    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())
