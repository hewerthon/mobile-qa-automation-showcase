#!/bin/bash

#adb kill-server

#adb -s emulator-5554 emu kill

adb devices | grep emulator | cut -f1 | while read line; do adb -s $line emu kill; done

#adb shell reboot -p