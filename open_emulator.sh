#!/bin/bash

nohup $ANDROID_HOME/emulator/emulator -avd emulator-5554 -no-boot-anim -no-snapshot > /dev/null 2>&1 &
${ANDROID_HOME}/platform-tools/adb wait-for-device shell 'while [[ -z $(getprop sys.boot_completed | tr -d '\r') ]]; do sleep 1; done; input keyevent 82'


${ANDROID_HOME}/platform-tools/adb devices

${ANDROID_HOME}/platform-tools/adb shell "su 0 setprop persist.sys.locale pt-PT";adb shell "su 0 setprop persist.sys.country PT";adb shell "su 0 setprop ctl.restart zygote"
sleep 30

# List devices open
$ANDROID_HOME/platform-tools/adb devices -l

$ANDROID_HOME/platform-tools/adb -s emulator-5554 shell getprop ro.build.version.release

$ANDROID_HOME/platform-tools/adb -s emulator-5554 shell getprop ro.build.version.sdk