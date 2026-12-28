import os
from datetime import time
import unittest
from tests.Android.F1_Login.login_android_test import TestLoginAndroid
from tests.Android.F6_Groups.groups_0_add_group_test import TestAddGroup
from tests.Android.F6_Groups.groups_1_add_photo_test import TestChangePhoto
from tests.Android.F6_Groups.groups_2_change_group_category_test import TestChangeCategory
from tests.Android.F6_Groups.groups_3_add_member_test import TestAddMember


class SuiteAndroidGroups(unittest.TestSuite):

    def setUp(self):
        print('Start suite')


def run_test():
    testSuite = unittest.TestSuite()
    testSuite.addTest(TestLoginAndroid('login_android_test'))
    testSuite.addTest(TestAddGroup('groups_0_add_group_test'))
    testSuite.addTest(TestChangePhoto('groups_1_add_photo_test'))
    testSuite.addTest(TestChangeCategory('groups_2_change_group_category_test'))
    testSuite.addTest(TestAddMember('groups_3_add_member_test'))

    return run_test


if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(run_test())