import os
from datetime import time
import unittest
from tests.Android.F1_Login.login_android_test import TestLoginAndroid
from tests.Android.F3_InOut.In_Out_3_sendMoneyDigitalBank_test import TestSendMoneyDigitalBank
from tests.Android.F3_InOut.In_Out_2_sendMoneyIbanInstant_test import TestSendMoneyIbanInstant
from tests.Android.F3_InOut.In_Out_8_sendMoneyIban_notInstant_test import TestSendMoneyIbanNotInstant
from tests.Android.F3_InOut.In_Out_0_sendMoneyMobilePay_test import TestSendMoneyMOBILEPAY
from tests.Android.F3_InOut.In_Out_1_withdrawMobilePay_test import TestWithdrawMobilePay
from tests.Android.F3_InOut.In_Out_11_recurring_digitalbank_test import TestRecurringDigitalBank
from tests.Android.F3_InOut.In_Out_12_recurring_iban_test import TestRecurringIban


class SuiteAndroidInOut(unittest.TestSuite):

    def setUp(self):
        print('start Test suite')


def run_test():
    testSuite = unittest.TestSuite()
    testSuite.addTest(TestLoginAndroid('login_android_test'))
    testSuite.addTest(TestSendMoneyMOBILEPAY('In_Out_0_sendMoneyMobilePay_test'))
    testSuite.addTest(TestSendMoneyIbanInstant('In_Out_1_sendMoneyIbanInstant_test'))
    testSuite.addTest(TestSendMoneyIbanNotInstant('In_Out_2_sendMoneyIban_notInstant_test'))
    testSuite.addTest(TestSendMoneyDigitalBank('In_Out_3_sendMoneyDigitalBank_test'))
    testSuite.addTest(TestWithdrawMobilePay('In_Out_1_withdrawMobilePay_test'))
    testSuite.addTest(TestRecurringDigitalBank('In_Out_11_recurring_digitalbank_test'))
    testSuite.addTest(TestRecurringIban('InOut.In_Out_12_recurring_iban_test'))
    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())
