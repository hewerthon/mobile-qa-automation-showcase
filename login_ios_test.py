import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[0]))
from utilities.env_config import get_env

import base64
import os
import time
from appium import webdriver
from appium.webdriver.common.touch_action import TouchAction
from bs4 import BeautifulSoup
from urllib.request import urlopen
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

currentDirectory: str = os.getcwd()
print(currentDirectory)

desired_caps = {
    "platformName": "iOS",
    "automationName": "XCUITest",
    "deviceName": "iPhone 11",
    "platformVersion": "13.1",
    "app": currentDirectory+"/app/mobilebank-QA.ipa",
    "language": "pt-PT",
    "locale": "pt",
    "noReset": 'false'
}
print(desired_caps)
driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)

driver.start_recording_screen()

driver.implicitly_wait(10)

btn_next = driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Próximo']").is_displayed()
print(btn_next)

if btn_next:
    driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Próximo']").click()
    driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Próximo']").click()
    driver.find_element_by_xpath("//XCUIElementTypeStaticText[@name='Iniciar']").click()
    #driver.find_element_by_xpath("//XCUIElementTypeButton[@name='Cancel']").click()


txt_title_welcome = driver.find_element_by_accessibility_id("BEM-VINDO!").text
print(txt_title_welcome)

txt_subtitle_welcome = driver.find_element_by_accessibility_id("Insere o n.º telemóvel").text
print(txt_subtitle_welcome)

txt_country = driver.find_element_by_xpath("//XCUIElementTypeTextField[@value='PT +351']").text
if txt_country != "PT +351":
    driver.find_element_by_accessibility_id("Search...").click()
    driver.find_element_by_accessibility_id("Search...").send_keys("Portugal")
    time.sleep(1)
    driver.find_element_by_accessibility_id("Portugal").click()

driver.find_element_by_xpath("//XCUIElementTypeTextField[@value='N.º telemóvel']").send_keys("900000005")

#driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Alterar o número'']').is_displayed()

driver.find_element_by_accessibility_id("Próximo").click()

txt_title_sms = driver.find_element_by_accessibility_id("VERIFICAR N.º").text
print(txt_title_sms)

time.sleep(5)


def get_sms():
    code = ""
    URL = "https://verification.examplebank.example/Sms"
    with urlopen(URL) as html_doc:
        text_html = html_doc.read()
        # print(text_html)
        soup = BeautifulSoup(text_html, "html.parser")
        for sms in soup.select("tr:nth-child(1) td:nth-child(2)"):
            code = sms.text.strip()
            # print(code)
    return code


time.sleep(10)

code = get_sms()

driver.find_element_by_xpath("//*[@type='XCUIElementTypeTextField']").send_keys(code)

time.sleep(3)

try:
    WebDriverWait(driver, 3).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//XCUIElementTypeStaticText[@name='O código de verificação é inválido.']")))
    driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Reenviar código"]').click()
    time.sleep(2)
    code = get_sms()
    driver.find_element_by_xpath("//*[@type='XCUIElementTypeTextField']").send_keys(code)

except Exception as e:
    print("Jump SMS code error")

time.sleep(10)
driver.find_element_by_xpath('//XCUIElementTypeButton[@name="btn back"]').is_displayed()
txt_title_def_code = driver.find_element_by_accessibility_id("INSERE O CÓDIGO").text
print(txt_title_def_code)
driver.find_element_by_accessibility_id("passcodeControl").is_displayed()
driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Esqueci-me!"]').is_displayed()


def input_code():
    for pin_digit in get_env("APP_TEST_PIN"):
        driver.find_element_by_xpath('//XCUIElementTypeButton[@name="' + pin_digit + '"]').click()


input_code()

time.sleep(5)

#input_code()

#driver.find_element_by_id("android:id/button1").click()
#driver.find_element_by_id("android:id/button2").click()

txt_title_new_device = driver.find_element_by_accessibility_id("Olá").text
print(txt_title_new_device)

txt_body_new_device = driver.find_element_by_accessibility_id("Estás a fazer um novo login na tua conta. Se estiveres a aceder de um novo dispositivo terás de reactivar algumas opções: - Apple Pay - Acesso através de dados biométricos Para ativar novamente, acede ao menu das Definições.").text
print(txt_body_new_device)

btn_info_new_device = driver.find_element_by_accessibility_id("icn faq")
btn_close = driver.find_element_by_accessibility_id("btn close")

time.sleep(10)

driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="Não, voltar atrás"]').is_displayed()
driver.find_element_by_xpath('//XCUIElementTypeButton[@name="OK, continuar"]').click()

time.sleep(10)

driver.find_element_by_xpath('//XCUIElementTypeStaticText[@name="“mobilebank QA” Would Like to Send You Notifications"]').is_displayed()
driver.find_element_by_accessibility_id('Notifications may include alerts, sounds, and icon badges. These can be configured in Settings.').is_displayed()
driver.find_element_by_accessibility_id('Don’t Allow').is_displayed()
driver.find_element_by_accessibility_id('Allow').click()

tutorial_progress = driver.find_element_by_id("com.example.mobilebank:id/indicator")
driver.find_element_by_accessibility_id("BEM-VINDO AO DIGITALBANK!").is_displayed()
driver.find_element_by_accessibility_id("No My digitalbank!, a página principal da tua app, tens novidades e informações sempre atualizadas").is_displayed()

driver.find_element_by_accessibility_id("Arrow").click()
driver.find_element_by_accessibility_id("Arrow").click()
driver.find_element_by_accessibility_id("Arrow").click()
driver.find_element_by_accessibility_id("Arrow").click()

driver.find_element_by_xpath('//XCUIElementTypeButton[@name="Sair"]').click()

driver.find_element_by_xpath('(//XCUIElementTypeButton[@name="icn groups"])[1]').is_displayed()
driver.find_element_by_xpath('(//XCUIElementTypeButton[@name="icn pending request"])[1]').is_displayed()
driver.find_element_by_xpath('(//XCUIElementTypeButton[@name="TOTAL GOALS"])[2]').is_displayed()

ts = time.strftime("%Y_%m_%d_%H_%M_%S")
activity_name = driver.current_activity
filename = activity_name+ts
time.sleep(3)
driver.save_screenshot("/Users/alice/Projects/mobile-qa-automation-framework-ios/Reports/"+filename+".png")

'''
Touch actions
TouchAction(driver) .press(x=318, y=972) .move_to(x=338, y=476) .release() .perform()
'''

touch = TouchAction(driver)
print(driver.get_display_density())
print(driver.get_window_size())
touch.press(x=200, y=800).move_to(x=200, y=200).release().perform()

for i in range(5):
    touch = TouchAction(driver)
    touch.press(x=200, y=800).move_to(x=200, y=200).release().perform()
    time.sleep(2)

'''
Video Recording 
    @start_recording_screen
    @stop_recording_screen
    @ Python convert to Base-64 in media(mp4 file
'''

video_record = driver.stop_recording_screen()
ts_video = time.strftime("%Y_%m_%d_%H_%M_%S")
activity_video = driver.current_activity
video_name = activity_video + ts_video

video_path = os.path.join("/Users/alice/Projects/mobile-qa-automation-framework-ios/Reports/", video_name + ".mp4")

with open(video_path, "wb") as vd:
    vd.write(base64.b64decode(video_record))

