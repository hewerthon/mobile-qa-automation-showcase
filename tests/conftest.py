#!/usr/bin/python
# -*- coding: utf8 -*-
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from utilities.env_config import get_env

import signal

import pytest
import requests
import time
import os
import json
import random
import subprocess
import platform
import psutil
from py.xml import html
from psutil._common import bytes2human
from datetime import datetime
from appium import webdriver
from selenium.common.exceptions import WebDriverException
from appium.webdriver.appium_service import AppiumService
from selenium.webdriver.remote.remote_connection import RemoteConnection
import sys
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import InvalidSessionIdException

driver = None
reportFolder = None
appFolder = None
device = None
appium_port_list = ['4723','4724','4725', '4726', '4727', '4728','4729']
appium_port = '4723'


def pytest_addoption(parser):
    parser.addoption(
        "--device", action="store", default="android"
    )

    parser.addoption(
        "--no_reset_app", action="store", default="true"
    )


@pytest.fixture(scope="class")
def setup(request):
    global driver
    global reportFolder
    global appFolder
    global device
    global appium_port_list
    global appium_port

    current_os = platform.system().lower()
    print(current_os)

    device = request.config.getoption("device")
    no_reset_app = request.config.getoption("no_reset_app")

    # appium_port = random.choice(appium_port_list)

    appium_service = AppiumService()

    # appium_service.stop()
    time.sleep(5)
    currentDirectory = os.getcwd()
    print("Current dir in Setup")
    print(currentDirectory)
    print("\n")
    now = datetime.now()
    dt_string = now.strftime("%Y-%m-%d-%H-%M-%S")

    if current_os == "darwin":
        appFolder = currentDirectory + "/app/"
        reportFolder = currentDirectory + "/Reports/"
    elif current_os == "windows":
        appFolder = currentDirectory + "\\app\\"
        reportFolder = currentDirectory + "\\Reports\\"
    elif current_os == "linux":
        appFolder = currentDirectory + "/app/"
        reportFolder = currentDirectory + "/Reports/"
    print("\n")
    print(appFolder)
    print(reportFolder)
    print("\n")
    if current_os == "darwin":

        def pprint_ntuple(nt):
            for name in nt._fields:
                value = getattr(nt, name)
                if name != 'percent':
                    value = bytes2human(value)
                print('%-10s : %7s' % (name.capitalize(), value))

        def main():
            print('MEMORY\n------')
            pprint_ntuple(psutil.virtual_memory())
            print('\nSWAP\n----')
            pprint_ntuple(psutil.swap_memory())

        print('\nGet info system: \n')
        main()
        print('\n')

    try:
        if current_os == "darwin":
            # number = random.randrange(4700, 4799, 4)
            # print(number)
            # appium_port = str(number)
            appium_port = random.choice(appium_port_list)
            # appium_service.start()
            return_code = subprocess.call(
                'appium -a 127.0.0.1 -p ' + appium_port + ' --relaxed-security > ' + reportFolder + 'appium_log_' + appium_port + '_' + dt_string + '.txt &',
                shell=True)
            print(return_code)
            time.sleep(15)
        elif current_os == "linux":
            # number = random.randrange(4700, 4799, 4)
            # print(number)
            # appium_port = str(number)
            appium_port = random.choice(appium_port_list)
            # appium_service.start()
            return_code = subprocess.call(
                'appium -a 127.0.0.1 -p ' + appium_port + ' --relaxed-security > ' + reportFolder + 'appium_log_' + appium_port + '_' + dt_string + '.txt &',
                shell=True)
            print(return_code)
            time.sleep(15)
        elif current_os == "windows":
            # os.system('cmd /c "appium -a 127.0.0.1 -p ' + appium_port + ' --relaxed-security"')
            # 'appium -a 127.0.0.1 -p ' + appium_port + ' --relaxed-security > ' + reportFolder + 'appium_log' + appium_port + '_' + dt_string + '.txt 2>&1 | out-null'
            # appium_service.start(args=['--address', '127.0.0.1', '-p', appium_port])
            # appium_service.start()
            time.sleep(5)

        print("\n")
        print("Appium is start port " + appium_port)
        time.sleep(10)
        url_appium = 'http://127.0.0.1:' + appium_port + '/wd/hub/status'
        r1 = requests.get(url_appium)
        print('Status Code Appium: ' + str(r1.status_code))
        print("\n")
    except WebDriverException as e:
        print(e)
        print("Error Start Appium")


    if device == "android":

        currentDirectory = os.getcwd()
        print("\nCurrent Dir Android by " + current_os)
        print(currentDirectory)

        with open('apk_file.txt') as file:
            apk_temp = file.read()
            apk_file = apk_temp.rstrip()
            print("\nAPK file")
            print(apk_file)

        desired_caps = {
            'platformName': 'Android',
            # 'platformVersion': '10',
            'automationName': 'UiAutomator2',
            'deviceName': 'emulator-5554',
            'app': appFolder + apk_file,
            'noReset': True,
            'autoGrantPermissions': True,
            'language': 'pt',
            'locale': 'pt',
            'appWaitDuration': 90000,
            'appWaitForLaunch': True,
            'androidInstallTimeout': 90000,
            'dontStopAppOnReset': True,
            'newCommandTimeout': 3600,
            'uiautomator2ServerInstallTimeout': 120000,
            'adbExecTimeout': 120000
        }
        print("Capability: \n")
        print(desired_caps)
        try:
            driver = webdriver.Remote('http://127.0.0.1:' + appium_port + '/wd/hub', desired_caps,
                                      direct_connection=True)

        except (Exception, SystemExit, TimeoutException, WebDriverException, NoSuchElementException, InvalidSessionIdException, InterruptedError) as error:
            print(error)
            kill_emulator = subprocess.call(
                'adb -s emulator-5554 emu kill',
                shell=True)
            print(kill_emulator)
            kill_server = subprocess.call(
                'adb kill-server',
                shell=True)
            print(kill_server)

            start_server = subprocess.call(
                'adb start-server',
                shell=True)
            print(start_server)

            start_emulator = subprocess.call(
                "nohup ${ANDROID_HOME}/emulator/emulator -avd emulator-5554 -no-boot-anim -no-snapshot > 2>&1 & ${ANDROID_HOME}/platform-tools/adb wait-for-device shell 'while [[ -z $(getprop sys.boot_completed | tr -d '\r') ]]; do sleep 1; done; input keyevent 82'",
                shell=True)
            print(start_emulator)

    elif device == "ios":
        currentDirectory = os.getcwd()
        print("\nCurrent Dir iOS by " + current_os)
        print(currentDirectory)

        with open('udid.txt') as file:
            udid_temp = file.read()
            udid = udid_temp.rstrip()
            print("\nUDID simulator")
            print(udid)

        desired_caps = {
            'platformName': 'iOS',
            'platformVersion': '13.1',
            'deviceName': 'iPhone 11',
            'automationName': 'XCUITest',
            'app': appFolder + 'mobilebank-QA-Candidate.ipa',
            'udid': udid,
            'calendarAccessAuthorized': True,
            'locationServicesEnabled': True,
            'locationServicesAuthorized': True,
            'autoAcceptAlerts': False,
            'language': 'pt-PT',
            'locale': 'pt',
            'noReset': True,
            'showIOSLog': False
        }
        print("Capability: \n")
        print(desired_caps)
        driver = webdriver.Remote('http://127.0.0.1:' + appium_port + '/wd/hub', desired_caps, direct_connection=True)

    request.cls.driver = driver
    yield

    #driver.close_app()
    appium_service.stop()
    if current_os == "darwin":
        # return_code = subprocess.call('killall -9 node', shell=True)
        # print(return_code)
        time.sleep(5)
    if current_os == "linux":
        '''return_code = subprocess.call('killall node', shell=True)
        print(return_code)
        time.sleep(5)'''
    elif current_os == "windows":
        # appium_service.start(args=['--address', '127.0.0.1', '-p', appium_port])
        time.sleep(5)

    print('\n\n')
    # info_system = json.loads(getSystemInfo())
    # print(info_system)


@pytest.fixture(scope="class")
def setup_reset(request):
    global driver
    global reportFolder
    global appFolder
    global device
    global appium_port_list
    global appium_port

    current_os = platform.system().lower()
    print(current_os)

    # info_system = json.loads(getSystemInfo())
    # print(info_system)

    device = request.config.getoption("device")

    appium_service = AppiumService()
    # appium_port = random.choice(appium_port_list)
    # appium_service.stop()

    now = datetime.now()
    dt_string = now.strftime("%Y-%m-%d-%H-%M-%S")
    currentDirectory = os.getcwd()
    print("Current dir in Setup Reset")
    print(currentDirectory)

    if current_os == "darwin":

        def pprint_ntuple(nt):
            for name in nt._fields:
                value = getattr(nt, name)
                if name != 'percent':
                    value = bytes2human(value)
                print('%-10s : %7s' % (name.capitalize(), value))

        def main():
            print('MEMORY\n------')
            pprint_ntuple(psutil.virtual_memory())
            print('\nSWAP\n----')
            pprint_ntuple(psutil.swap_memory())

        print('\nGet info system: \n')
        main()
        print('\n')

    if current_os == "darwin":
        appFolder = currentDirectory + "/app/"
        reportFolder = currentDirectory + "/Reports/"
    elif current_os == "linux":
        appFolder = currentDirectory + "/app/"
        reportFolder = currentDirectory + "/Reports/"
    elif current_os == "windows":
        appFolder = currentDirectory + "\\app\\"
        reportFolder = currentDirectory + "\\Reports\\"
    print(appFolder)
    print(reportFolder)

    try:
        if current_os == "darwin":
            # number = random.randrange(4700, 4799, 4)
            # print(number)
            # appium_port = str(number)
            appium_port = random.choice(appium_port_list)
            # appium_service.start()
            return_code = subprocess.call(
                'appium -a 127.0.0.1 -p ' + appium_port + ' --relaxed-security > ' + reportFolder + 'appium_log_' + appium_port + '_' + dt_string + '.txt &',
                shell=True)
            print(return_code)
            time.sleep(15)
        elif current_os == "linux":
            # number = random.randrange(4700, 4799, 4)
            # print(number)
            # appium_port = str(number)
            appium_port = random.choice(appium_port_list)
            # appium_service.start()
            return_code = subprocess.call(
                'appium -a 127.0.0.1 -p ' + appium_port + ' --relaxed-security > ' + reportFolder + 'appium_log_' + appium_port + '_' + dt_string + '.txt &',
                shell=True)
            print(return_code)
            time.sleep(15)
        elif current_os == "windows":
            # os.system('cmd /c "appium -a 127.0.0.1 -p ' + appium_port + ' --relaxed-security"')
            # 'appium -a 127.0.0.1 -p ' + appium_port + ' --relaxed-security > ' + reportFolder + 'appium_log' + appium_port + '_' + dt_string + '.txt 2>&1'
            # appium_service.start(args=['--address', '127.0.0.1', '-p', appium_port])
            # appium_service.start()
            time.sleep(5)
        print("\n")
        print("Appium is start port " + appium_port)
        time.sleep(10)
        url_appium = 'http://127.0.0.1:' + appium_port + '/wd/hub/status'
        r1 = requests.get(url_appium)
        print("Status code Appium: " + str(r1.status_code))
        print("\n")
    except WebDriverException as e:
        print(e)
        print("Error Start Appium")

    if device == "android":
        print("Current Dir Android by " + current_os)
        currentDirectory = os.getcwd()
        print(currentDirectory)

        with open('apk_file.txt') as file:
            apk_temp = file.read()
            apk_file = apk_temp.rstrip()
            print("\nAPK file")
            print(apk_file)

        desired_caps = {
            'platformName': 'Android',
            # 'platformVersion': '10',
            'automationName': 'UiAutomator2',
            'deviceName': 'emulator-5554',
            'app': appFolder + apk_file,
            'noReset': False,
            'autoGrantPermissions': True,
            'language': 'pt',
            'locale': 'pt',
            'appWaitDuration': 90000,
            'androidInstallTimeout': 90000,
            'dontStopAppOnReset': True,
            'newCommandTimeout': 3600,
            'uiautomator2ServerInstallTimeout': 120000,
            'appWaitForLaunch': True,
            'adbExecTimeout': 120000
        }
        print("Capability: \n")
        print(desired_caps)
        #driver = webdriver.Remote('http://127.0.0.1:' + appium_port + '/wd/hub', desired_caps, direct_connection=True)
        try:
            driver = webdriver.Remote('http://127.0.0.1:' + appium_port + '/wd/hub', desired_caps, direct_connection=True)

        except (Exception, SystemExit, TimeoutException, WebDriverException, NoSuchElementException, InvalidSessionIdException, InterruptedError) as error:
            print(error)
            kill_emulator = subprocess.call(
                'adb -s emulator-5554 emu kill',
                shell=True)
            print(kill_emulator)
            kill_server = subprocess.call(
                'adb kill-server',
                shell=True)
            print(kill_server)

            start_server = subprocess.call(
                'adb start-server',
                shell=True)
            print(start_server)

            start_emulator = subprocess.call(
                "nohup ${ANDROID_HOME}/emulator/emulator -avd emulator-5554 -no-boot-anim -no-snapshot > 2>&1 & ${ANDROID_HOME}/platform-tools/adb wait-for-device shell 'while [[ -z $(getprop sys.boot_completed | tr -d '\r') ]]; do sleep 1; done; input keyevent 82'",
                shell=True)
            print(start_emulator)

    elif device == "ios":
        currentDirectory = os.getcwd()
        print("Current Dir iOS by " + current_os)
        print(currentDirectory)

        with open('udid.txt') as file:
            udid_temp = file.read()
            udid = udid_temp.rstrip()
            print("\nUDID simulator")
            print(udid)

        desired_caps = {
            'platformName': 'iOS',
            'automationName': 'XCUITest',
            'deviceName': 'iPhone 11',
            'platformVersion': '13.1',
            'calendarAccessAuthorized': True,
            'locationServicesEnabled': True,
            'locationServicesAuthorized': True,
            'autoAcceptAlerts': False,
            'app': appFolder + 'mobilebank-QA-Candidate.ipa',
            'language': 'pt-PT',
            'locale': 'pt',
            'noReset': False,
            'udid': udid,
            'showIOSLog': False
        }
        print("Capability: \n")
        print(desired_caps)
        driver = webdriver.Remote('http://127.0.0.1:' + appium_port + '/wd/hub', desired_caps, direct_connection=True)

    request.cls.driver = driver
    yield

    #driver.close_app()
    appium_service.stop()

    if current_os == "darwin":
        # return_code = subprocess.call('killall -9 node', shell=True)
        # print(return_code)
        time.sleep(5)
    elif current_os == "windows":
        # appium_service.start(args=['--address', '127.0.0.1', '-p', appium_port])
        time.sleep(5)

    print('\n\n')
    # getSystem()
    # info_system = json.loads(getSystemInfo())
    # print(info_system)

def _capture_screenshot(file_name):
    pass


@pytest.mark.hookwrapper
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
        :param item:
    """
    current_os = platform.system().lower()
    print("\nOS: " + current_os)

    # os.chdir('../')
    currentDirectory = os.getcwd()
    print("\nCurrent Dir Hook")
    print(currentDirectory)
    print("Capability: \n")
    if current_os == 'windows':
        os.chdir(currentDirectory + '\\Reports\\')
    elif current_os == 'darwin':
        os.chdir(currentDirectory + '/Reports/')
    elif current_os == 'linux':
        os.chdir(currentDirectory + '/Reports/')

    try:
        pytest_html = item.config.pluginmanager.getplugin('html')
        outcome = yield
        report = outcome.get_result()
        extra = getattr(report, 'extra', [])

        if report.when == 'call' or report.when == "setup":

            xfail = hasattr(report, 'wasxfail')
            if (report.skipped and xfail) or (report.failed and not xfail):
                file_name = report.nodeid.replace("::", "_") + ".png"
                _capture_screenshot(file_name)
                if file_name:
                    html = '<div><img src="%s" alt="screenshot" style="width:400px;height:600px;" ' \
                           'onclick="window.open(this.src)" align="right"/></div>' % file_name
                    extra.append(pytest_html.extras.html(html))
            report.extra = extra
    except Exception as e:
        print(e)
        print("Do not possible call function to get screenshots has error")

    print("\nCurrent in generate Report")
    currentDirectory = os.getcwd()
    print(currentDirectory)
    if current_os == 'windows':
        os.chdir('../')
        currentDirectory = os.getcwd()
    elif current_os == 'darwin':
        os.chdir('../')
        currentDirectory = os.getcwd()
    elif current_os == 'linux':
        os.chdir('../')
        currentDirectory = os.getcwd()

    print("\nCurrent after exit Report function")
    print(currentDirectory)
    print("\n\n")


def _capture_screenshot(file_name):
    try:
        driver.get_screenshot_as_file(file_name)
    except Exception as e:
        print(e)
        print("Do not possible call function to take screenshot")


def pytest_configure(config):
    if device == 'android':
        url_daily = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-android/distribution_groups/daily%20releases/releases/latest'
        headers = {'X-API-Token': get_env("DISTRIBUTION_API_TOKEN")}
        get_url_daily = requests.get(url_daily, headers=headers)
        obj_daily = json.loads(get_url_daily.content)
        config._metadata['Build Release'] = obj_daily['short_version']
        config._metadata['Build ID'] = obj_daily['id']

    elif device == 'ios':
        url_daily = 'https://distribution.example.com/v0.1/apps/example-org/example-bank-ios/releases/'
        headers = {'X-API-Token': get_env("DISTRIBUTION_API_TOKEN")}
        get_url_daily = requests.get(url_daily, headers=headers)
        obj_daily = json.loads(get_url_daily.content)
        config._metadata['Build Release'] = obj_daily[1]['short_version']
        config._metadata['Build ID'] = obj_daily['id']
        config._metadata['Uploaded date'] = obj_daily[1]['uploaded_at']
