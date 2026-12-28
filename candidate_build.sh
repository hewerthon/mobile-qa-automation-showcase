die() {
    echo "$*" >&2
    exit 1
}
cd ~/mobilebank-ios

#git checkout hotfix/1.11.2

#git reset --hard

#git pull origin hotfix/1.11.2
#git pull origin hotfix/1.11.2

#cp -f ~/Documents/Flags/E.FeatureFlag.swift ~/mobilebank-ios/DevTools/E.FeatureFlag.swift

make carthage_extract

appname='mobilebank QA'
config='Debug (QA)'
sdk='iphonesimulator'
project_dir='~/Projects/mobilebank-ios'

echo using configuration $config

#echo updating version number
#agvtool bump -all
#fullversion="$(agvtool mvers -terse1)($(agvtool vers -terse))"
#echo building version $fullversion

/Applications/Xcode.app/Contents/Developer/usr/bin/xcodebuild -sdk iphonesimulator archive ARCHS=x86_64 VALID_ARCHS=x86_64 -workspace mobilebank.xcworkspace -scheme "mobilebank QA" -configuration "Release (QA)" -archivePath ~/IOSBuild/ReleaseMobileBankApp.xcarchive || die "build failed"

echo making ipa...
# packaging
cd ~/IOSBuild/ReleaseMobileBankApp.xcarchive/Products/Applications || die "no such directory"
rm -rf Payload
rm -f "$appname".*.ipa
mkdir Payload
mv "$appname.app" ~/IOSBuild/ReleaseMobileBankApp.xcarchive/Products/Applications/Payload/

ipaname="mobilebank-QA.$(date "+%Y-%m-%d-%H-%M-%S").ipa"
zip -r $ipaname Payload

mv ~/IOSBuild/ReleaseMobileBankApp.xcarchive/Products/Applications/$ipaname ~/mobile-qa-automation-framework/tests/app/mobilebank-QA-Candidate.ipa

cp ~/mobile-qa-automation-framework/tests/app/mobilebank-QA-Candidate.ipa ~/Documents/mobilebank-ios-katalon/

ls -l ~/mobile-qa-automation-framework/tests/app/mobilebank-QA-Candidate.ipa
echo finished making $ipaname

#cd ~/mobile-qa-automation-framework/

#git checkout master
#git add .
#git commit -am "Update ipa file of candidate release"
#git push origin master