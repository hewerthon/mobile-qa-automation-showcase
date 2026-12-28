import os
from datetime import time
import unittest

from tests.Android.F1_Login.login_android_test import TestLoginAndroid
#from tests.Android.F3_InOut.In_Out_7_telcoPaymentsInvoice_test import TestMobilePaymentsInvoice
from tests.Android.F3_InOut.In_Out_6_telcoPayments_test import TestMobilePayments
#from tests.Android.F3_InOut.In_Out_9_split_bill_manual_test import TestSplitBillManual
#from tests.Android.F3_InOut.In_Out_10_split_bill_importing_timeline_test import TestSplitBillTimeline
#from tests.Android.F3_InOut.In_Out_4_servicePayment_test import TestServicePayment
#from tests.Android.F3_InOut.In_Out_5_statePayment_test import TestStatePayment


class SuiteAndroidInOut(unittest.TestSuite):

    def setUp(self):
        print('start Test suite')


def run_test():
    testSuite = unittest.TestSuite()
    testSuite.addTest(TestLoginAndroid('login_android_test'))
    #testSuite.addTest(TestServicePayment('In_Out_4_servicePayment_test'))
    #testSuite.addTest(TestStatePayment('In_Out_5_statePayment_test'))
    testSuite.addTest(TestMobilePayments('In_Out_6_telcoPayments_test'))
    #testSuite.addTest(TestMobilePaymentsInvoice('In_Out_7_telcoPaymentsInvoice_test'))
    #testSuite.addTest(TestSplitBillManual('In_Out_9_split_bill_manual_test'))
    #testSuite.addTest(TestSplitBillTimeline('In_Out_10_split_bill_importing_timeline_test'))

    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())