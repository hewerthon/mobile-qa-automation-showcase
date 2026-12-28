import unittest

from tests.iOS.F1_Login.Login_00_test import Test_00_Login_IOS
from tests.iOS.F7_Settings.Settings_01_create_contact_digitalbank_test import Test_01_Create_Contact_DigitalBank_IOS
from tests.iOS.F7_Settings.Settings_02_create_contact_mobilepay_test import Test_02_Create_Contact_MOBILEPAY_IOS
from tests.iOS.F7_Settings.Settings_03_create_contact_iban_test import Test_03_Create_Contact_IBAN_IOS
from tests.iOS.F7_Settings.Settings_04_trust_contact_test import Test_04_Trust_Contact_IOS
'''from tests.iOS.F7_Settings.Settings_05_profile_view_changes_test import Test_05_Profile_View_Changes_IOS'''
'''from tests.iOS.F7_Settings.Settings_06_change_passcode_test import Test_06_Change_PassCode_IOS'''
'''from tests.iOS.F7_Settings.Settings_07_profile_view_share_iban_test import Test_07_Profile_View_Share_Iban_IOS'''
from tests.iOS.F7_Settings.Settings_08_settings_share_iban_test import Test_08_Settings_Share_Iban_IOS
'''from tests.iOS.F7_Settings.Settings_09_cards_virtual_card_check_test import Test_09_Cards_virtual_card_check_IOS'''
'''from tests.iOS.F7_Settings.Settings_10_cards_virtual_card_change_controls_test import Test_10_Cards_virtual_card_check_IOS'''
'''from tests.iOS.F7_Settings.Settings_11_cards_physical_card_request_card_test import Test_11_Cards_physical_card_request_card_IOS'''
from tests.iOS.F7_Settings.Settings_12_bank_statement_test import Test_12_Bank_Statement_IOS
from tests.iOS.F7_Settings.Settings_13_permissions_test import Test_13_Permissions_IOS
from tests.iOS.F7_Settings.Settings_14_notifications_test import Test_14_Notifications_IOS
''' Need ID to this screen
from tests.iOS.F7_Settings.Settings_15_others_accounts_create_consents_test import Test_15_Others_Accounts_Create_consents_IOS
from tests.iOS.F7_Settings.Settings_16_others_accounts_delete_consents_test import Test_16_Others_Accounts_Delete_consents_IOS
'''
''' Enable settings 2 suite
from tests.iOS.F7_Settings.Settings_17_help_check_links_test import Test_17_Help_Check_Links_IOS
from tests.iOS.F7_Settings.Settings_18_about_digitalbank_who_we_are_test import Test_18_About_DigitalBank_Who_We_Are_IOS
from tests.iOS.F7_Settings.Settings_19_about_digitalbank_contact_digitalbank_test import Test_19_About_DigitalBank_Contact_DigitalBank_IOS
from tests.iOS.F7_Settings.Settings_20_about_digitalbank_check_documents_legal_test import Test_20_About_DigitalBank_Check_Documents_Legals_IOS
from tests.iOS.F7_Settings.Settings_21_about_digitalbank_invite_friends_test import Test_21_About_DigitalBank_Invite_Friends_IOS
from tests.iOS.F7_Settings.Settings_22_about_digitalbank_facebook_test import Test_22_About_DigitalBank_Facebook_IOS
from tests.iOS.F7_Settings.Settings_23_about_digitalbank_instagram_test import Test_23_About_DigitalBank_Instagram_IOS
from tests.iOS.F7_Settings.Settings_24_about_digitalbank_youtube_test import Test_24_About_DigitalBank_YouTube_IOS
from tests.iOS.F7_Settings.Settings_25_help_logout_test import Test_25_logout_IOS
'''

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
    testSuite.addTest(Test_01_Create_Contact_DigitalBank_IOS('Settings_01_create_contact_digitalbank_test'))
    testSuite.addTest(Test_02_Create_Contact_MOBILEPAY_IOS('Settings_02_create_contact_mobilepay_test'))
    testSuite.addTest(Test_03_Create_Contact_IBAN_IOS('Settings_03_create_contact_iban_test'))
    testSuite.addTest(Test_04_Trust_Contact_IOS('Settings_04_trust_contact_test'))
    '''testSuite.addTest(Test_05_Profile_View_Changes_IOS('Settings_05_profile_view_changes_test'))'''
    '''testSuite.addTest(Test_06_Change_PassCode_IOS('Settings_06_change_passcode_test'))'''
    '''testSuite.addTest(Test_07_Profile_View_Share_Iban_IOS('Settings_07_profile_view_share_iban_test'))'''
    testSuite.addTest(Test_08_Settings_Share_Iban_IOS('Settings_08_settings_share_iban_test'))
    '''testSuite.addTest(Test_09_Cards_virtual_card_check_IOS('Settings_09_cards_virtual_card_check_test'))'''
    '''testSuite.addTest(Test_10_Cards_virtual_card_check_IOS('Settings_10_cards_virtual_card_change_controls_test'))'''
    '''testSuite.addTest(Test_11_Cards_physical_card_request_card_IOS('Settings_11_cards_physical_card_request_card_test'))'''
    testSuite.addTest(Test_12_Bank_Statement_IOS('Settings_12_bank_statement_test'))
    testSuite.addTest(Test_13_Permissions_IOS('Settings_13_permissions_test'))
    testSuite.addTest(Test_14_Notifications_IOS('Settings_14_notifications_test'))
    '''testSuite.addTest(Test_15_Others_Accounts_Create_consents_IOS('Settings_15_others_accounts_create_consents_test'))
    testSuite.addTest(Test_16_Others_Accounts_Delete_consents_IOS('Settings_16_others_accounts_delete_consents_test'))
    testSuite.addTest(Test_17_Help_Check_Links_IOS('Settings_17_help_check_links_test'))
    testSuite.addTest(Test_18_About_DigitalBank_Who_We_Are_IOS('Settings_18_about_digitalbank_who_we_are_test'))
    testSuite.addTest(Test_19_About_DigitalBank_Contact_DigitalBank_IOS('Settings_19_about_digitalbank_contact_digitalbank_test'))
    testSuite.addTest(Test_20_About_DigitalBank_Check_Documents_Legals_IOS('Settings_20_about_digitalbank_check_documents_legal_test'))
    testSuite.addTest(Test_21_About_DigitalBank_Invite_Friends_IOS('Settings_21_about_digitalbank_invite_friends_test'))
    testSuite.addTest(Test_22_About_DigitalBank_Facebook_IOS('Settings_22_about_digitalbank_facebook_test'))
    testSuite.addTest(Test_23_About_DigitalBank_Instagram_IOS('Settings_23_about_digitalbank_instagram_test'))
    testSuite.addTest(Test_24_About_DigitalBank_YouTube_IOS('Settings_24_about_digitalbank_youtube_test'))
    testSuite.addTest(Test_25_logout_IOS('Settings_25_help_logout_test'))'''
    print(testSuite)
    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())
