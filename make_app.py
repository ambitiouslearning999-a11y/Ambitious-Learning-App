import os, subprocess
os.makedirs("app/src/main/java/com/ambitious/learning", exist_ok=True)
open("settings.gradle", "w").write('rootProject.name = "AmbitiousLearning"\ninclude ":app"\n')
open("build.gradle", "w").write('''buildscript {
repositories { google(); mavenCentral() }
dependencies { classpath "com.android.tools.build:gradle:8.2.2" }
}
allprojects { repositories { google(); mavenCentral() } }
''')
open("app/build.gradle", "w").write('''apply plugin: "com.android.application"
android {
namespace "com.ambitious.learning"
compileSdk 34
defaultConfig {
applicationId "com.ambitious.learning"
minSdk 23
targetSdk 34
versionCode 1
versionName "1.0"
}
}
''')
lt, gt = chr(60), chr(62)
manifest = f'''{lt}?xml version="1.0" encoding="utf-8"?{gt}
{lt}manifest xmlns:android="http://schemas.android.com/apk/res/android"{gt}
{lt}uses-permission android:name="android.permission.INTERNET"/{gt}
{lt}application android:label="Ambitious Learning" android:usesCleartextTraffic="true" android:theme="@android:style/Theme.NoTitleBar"{gt}
{lt}activity android:name=".MainActivity" android:exported="true" android:configChanges="orientation|screenSize"{gt}
{lt}intent-filter{gt}
{lt}action android:name="android.intent.action.MAIN"/{gt}
{lt}category android:name="android.intent.category.LAUNCHER"/{gt}
{lt}/intent-filter{gt}
{lt}/activity{gt}
{lt}/application{gt}
{lt}/manifest{gt}'''
open("app/src/main/AndroidManifest.xml", "w").write(manifest)
java_code = '''package com.ambitious.learning;
import android.app.Activity;
import android.os.Bundle;
import android.view.WindowManager;
import android.webkit.CookieManager;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
public class MainActivity extends Activity {
private WebView w;
@Override
protected void onCreate(Bundle b) {
super.onCreate(b);
getWindow().setFlags(WindowManager.LayoutParams.FLAG_SECURE, WindowManager.LayoutParams.FLAG_SECURE);
w = new WebView(this);
setContentView(w);
WebSettings s = w.getSettings();
s.setJavaScriptEnabled(true);
s.setDomStorageEnabled(true);
s.setBuiltInZoomControls(true);
s.setDisplayZoomControls(false);
CookieManager.getInstance().setAcceptCookie(true);
CookieManager.getInstance().setAcceptThirdPartyCookies(w, true);
w.setWebViewClient(new WebViewClient());
w.loadUrl("https://ambitious-learning.vercel.app");
}
@Override
public void onBackPressed() {
if (w.canGoBack()) w.goBack();
else super.onBackPressed();
}
}'''
open("app/src/main/java/com/ambitious/learning/MainActivity.java", "w").write(java_code)
subprocess.run(["gradle", "assembleDebug"], check=True)
