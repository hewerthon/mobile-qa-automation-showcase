die() {
    echo "$*" >&2
    exit 1
}
cd ~/Projects/mobilebank-ios

git checkout release/1.7.0

git reset --hard

git pull origin release/1.7.0

cp -f ~/Documents/DevTools+Extensions.swift ~/mobilebank-ios/mobilebank/DevTools/DevTools+Extensions.swift
cp -f ~/Documents/FeatureFlag.swift ~/mobilebank-ios/mobilebank/DevTools/FeatureFlag.swift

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

mv ~/IOSBuild/ReleaseMobileBankApp.xcarchive/Products/Applications/$ipaname ~/Documents/mobilebank-ios-katalon/mobilebank-QA-Candidate-Prod.ipa

ls -l ~/Documents/mobilebank-ios-katalon/mobilebank-QA-Candidate-Prod.ipa
echo finished making $ipaname

cd ~/Documents/mobilebank-ios-katalon/

git checkout candidate_prod
git add .
git commit -am "Update ipa file of candidate prod release"
git push origin candidate_prod