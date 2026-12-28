#!/bin/bash

# This file comes from https://github.com/appium/ruby_lib_core

# This script was copy-pasted from https://docs.microsoft.com/en-us/azure/devops/pipelines/languages/android?view=azure-devops#test-on-the-android-emulator
# with some changes

# Install AVD files
declare -r emulator="system-images;android-${ANDROID_SDK_VERSION};google_apis;x86"
echo "y" | ${ANDROID_HOME}/tools/bin/sdkmanager --install "$emulator"

# Install AVD files - Download images-29
echo "y" | ${ANDROID_HOME}/tools/bin/sdkmanager --install 'system-images;android-29;google_apis;x86'

# Show a list of emulators
echo "\n Device name "
${ANDROID_HOME}/tools/bin/avdmanager list
${ANDROID_HOME}/emulator/emulator -list-avds

# Create emulator
#echo "no" | ${ANDROID_HOME}/tools/bin/avdmanager create avd -d "Nexus 6" -n QA -k "${emulator}" --force

echo "no" | ${ANDROID_HOME}/tools/bin/avdmanager create avd -n emulator-5554 -k 'system-images;android-29;google_apis;x86' --force --device "Nexus 6P"

#echo ${ANDROID_HOME}/emulator/emulator -list-avds
#$ANDROID_HOME/emulator/emulator -list-avds

echo "Starting emulator"

# Start emulator in background
nohup $ANDROID_HOME/emulator/emulator -avd emulator-5554 -no-boot-anim -no-snapshot > $(agent.buildDirectory)/s/tests/Reports/android-log-$(date "+%Y-%m-%d-%H-%M-%S").txt 2>&1 &
${ANDROID_HOME}/platform-tools/adb wait-for-device shell 'while [[ -z $(getprop sys.boot_completed | tr -d '\r') ]]; do sleep 1; done; input keyevent 82'

#nohup ${ANDROID_HOME}/emulator/emulator -avd QA -no-boot-anim -no-snapshot > $(agent.buildDirectory)/s/tests/Reports/android-log-$(date "+%Y-%m-%d-%H-%M-%S").txt 2>&1 &
#nohup ${ANDROID_HOME}/emulator/emulator -avd QA -no-boot-anim -no-snapshot > /dev/null 2>&1 &
#${ANDROID_HOME}/platform-tools/adb wait-for-device shell 'while [[ -z $(getprop sys.boot_completed | tr -d '\r') ]]; do sleep 1; done; input keyevent 82'
sleep 360
${ANDROID_HOME}/platform-tools/adb devices -l

$ANDROID_HOME/platform-tools/adb -s emulator-5554 shell getprop ro.build.version.release

$ANDROID_HOME/platform-tools/adb -s emulator-5554 shell getprop ro.build.version.sdk

${ANDROID_HOME}/platform-tools/adb shell "su 0 setprop persist.sys.locale pt-PT";adb shell "su 0 setprop persist.sys.country PT";adb shell "su 0 setprop ctl.restart zygote"
sleep 90

echo "Emulator started"