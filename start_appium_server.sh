#!/bin/bash

nohup appium -a 127.0.0.1 -p 4723 --relaxed-security > $(agent.buildDirectory)/s/tests/Reports/appium-log-4723-$(date "+%Y-%m-%d-%H-%M-%S").txt 2>&1 &
nohup appium -a 127.0.0.1 -p 4723 --relaxed-security > ~/mobile-qa-automation-framework/tests/Reports/appium-log-4723-$(date "+%Y-%m-%d-%H-%M-%S").txt 2>&1 &

nohup appium -a 127.0.0.1 -p 4724 --relaxed-security > $(agent.buildDirectory)/s/tests/Reports/appium-log-4724-$(date "+%Y-%m-%d-%H-%M-%S").txt 2>&1 &
nohup appium -a 127.0.0.1 -p 4724 --relaxed-security > ~/mobile-qa-automation-framework/tests/Reports/appium-log-4724-$(date "+%Y-%m-%d-%H-%M-%S").txt 2>&1 &

nohup appium -a 127.0.0.1 -p 4725 --relaxed-security > $(agent.buildDirectory)/s/tests/Reports/appium-log-4725-$(date "+%Y-%m-%d-%H-%M-%S").txt 2>&1 &
nohup appium -a 127.0.0.1 -p 4725 --relaxed-security > ~/mobile-qa-automation-framework/tests/Reports/appium-log-4725-$(date "+%Y-%m-%d-%H-%M-%S").txt 2>&1 &