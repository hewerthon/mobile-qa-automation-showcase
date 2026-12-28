import unittest
from tests.iOS.F1_Login.Login_00_test import Test_00_Login_IOS
from tests.iOS.F3_In_Out.In_Out_01_pending_request_digitalbank_test import Test_01_Pending_Request_DigitalBank_IOS
#from tests.iOS.F3_In_Out.In_Out_02_pending_request_mobilepay_test import Test_02_Pending_Request_MobilePay_IOS
from tests.iOS.F3_In_Out.In_Out_03_split_bills_digitalbank_test import Test_03_Split_Bills_DigitalBank_IOS


class SuitAndroid(unittest.TestSuite):
    '''def setUp(self):
        def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_xpath('//XCUIElementTypeButton[@name="' + pin_digit + '"]').click()
        time.sleep(20)
        input_code()'''


def run_test():
    testSuite = unittest.TestSuite()
    testSuite.addTest(Test_00_Login_IOS('Login_00_test'))
    testSuite.addTest(Test_01_Pending_Request_DigitalBank_IOS('In_Out_01_pending_request_digitalbank_test'))
    #testSuite.addTest(Test_02_Pending_Request_MobilePay_IOS('In_Out_02_pending_request_mobilepay_test'))
    testSuite.addTest(Test_03_Split_Bills_DigitalBank_IOS('In_Out_03_split_bills_digitalbank_test'))
    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())
