import os
from datetime import time
import unittest
from tests.Android.F1_Login.login_android_test import TestLoginAndroid
from tests.Android.F7_Settings.settings_4_trusted_contact_test import TestAddTrustedContact
from tests.Android.F7_Settings.settings_2_add_mobilepay_contact_test import TestAddMOBILEPAYContact
from tests.Android.F7_Settings.settings_3_add_iban_contact_test import TestAddIbanContact
from tests.Android.F7_Settings.settings_7_logout_test import TestLogout
from tests.Android.F7_Settings.settings_5_profileView_shareIban_test import TestProfileViewShareIban
from tests.Android.F7_Settings.settings_6_profileView_change_name_test import TestProfileViewChangeName
from tests.Android.F7_Settings.settings_1_add_digitalbank_contact_test import TestAddDigitalBankContact



class SuiteAndroidSettings(unittest.TestSuite):


    def setUp(self):
        '''def input_code():
            for pin_digit in get_env("APP_TEST_PIN"):
                self.driver.find_element_by_id("com.example.mobilebank:id/digit" + pin_digit).click()

        time.sleep(2)
        input_code()'''


def run_test():

    testSuite = unittest.TestSuite()
    testSuite.addTest(TestLoginAndroid('login_android_test'))
    testSuite.addTest(TestAddMOBILEPAYContact('settings_2_add_mobilepay_contact_test'))
    testSuite.addTest(TestAddTrustedContact('settings_4_trusted_contact_test'))
    testSuite.addTest(TestAddIbanContact('settings_3_add_iban_contact_test'))
    
    testSuite.addTest(TestProfileViewChangeName('settings_6_profileView_change_name_test'))
    testSuite.addTest(TestProfileViewShareIban('settings_5_profileView_shareIban_test'))
    testSuite.addTest(TestAddDigitalBankContact('settings_1_add_digitalbank_contact_test'))

    testSuite.addTest(TestLogout('settings_7_logout_test'))

    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())