E:\\SDK\\cmdline-tools\\latest\\bin\\sdkmanager --list

E:\\SDK\\cmdline-tools\\latest\\bin\\sdkmanager --install "system-images;android-29;google_apis;x86"

E:\\SDK\\cmdline-tools\\latest\\bin\\avdmanager create avd -d "Nexus 6P" -n emulator-5556 -k "system-images;android-29;google_apis;x86" --force  -p C:\\Users\\alice\\Projects\\mobile-qa-automation-framework\\Drives\\emulator-5556.avd
E:\\SDK\\cmdline-tools\\latest\\bin\\avdmanager create avd -d "Nexus 6P" -n emulator-5556 -k "system-images;android-29;google_apis;x86" --force  -p C:\\Users\\alice\\.android\\avd\\emulator-5556.avd

emulator -list-avds

emulator -avd emulator-5554 -no-boot-anim -no-snapshot  > C:\\Users\\alice\\Projects\\mobile-qa-automation-framework\\tests\\Reports\\android_log.txt 2>&1

adb shell "su 0 setprop persist.sys.locale pt-PT";
adb shell "su 0 setprop persist.sys.country PT";
adb shell "su 0 setprop ctl.restart zygote"

adb devices -l