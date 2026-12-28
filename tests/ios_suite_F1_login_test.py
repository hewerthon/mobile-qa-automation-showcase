import unittest
from tests.iOS.F1_Login.Login_00_test import Test_00_Login_IOS


class SuitAndroid(unittest.TestSuite):
    '''def setUp(self):
        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()
        time.sleep(20)
        input_code()'''


'''class SequentialTestLoader(unittest.TestLoader):
    def getTestCaseNames(self, testCaseClass):
        test_names = super().getTestCaseNames(testCaseClass)
        testcase_methods = list(testCaseClass.__dict__.keys())
        test_names.sort(key=testcase_methods.index)
        
        unittest.main(testLoader=utils.SequentialTestLoader())
        return test_names'''


def run_test():
    testSuite = unittest.TestSuite()
    testSuite.addTest(Test_00_Login_IOS('Login_00_test'))
    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())
