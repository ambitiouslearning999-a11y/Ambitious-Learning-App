import glob, os, shutil, subprocess, urllib.request, zipfile
if os.path.exists("Ambitious-Learning-Protected.apk"): os.sys.exit(0)
j17 = os.environ.get("JAVA_HOME_17_X64") or (glob.glob("/usr/lib/jvm/17") + [""])
os.environ["JAVA_HOME"] = j17 or os.environ.get("JAVA_HOME", "")
os.environ["PATH"] = (os.path.join(j17, "bin") + ":" if j17 else "") + os.environ.get("PATH", "")
sdk = os.environ.get("ANDROID_HOME") or os.environ.get("ANDROID_SDK_ROOT") or "/usr/local/lib/android/sdk"
os.makedirs(os.path.join(sdk, "licenses"), exist_ok=True)
open(os.path.join(sdk, "licenses", "android-sdk-license"), "w").write("\n24333f8a63b6825ea9c5514f83c2829b004d1fee\n")
open(os.path.join(sdk, "licenses", "android-sdk-preview-license"), "w").write("\n84831b9409646a918e30573bab4c9c91346d8abd\n")
sdkman = os.path.join(sdk, "cmdline-tools", "latest", "bin", "sdkmanager")
if os.path.exists(sdkman): subprocess.run([sdkman, "platforms;android-34", "build-tools;34.0.0"], input=b"y\ny\ny\ny\ny\n", check=False)
urllib.request.urlretrieve("https://services.gradle.org/distributions/gradle-8.5-bin.zip", "gradle.zip")
with zipfile.ZipFile("gradle.zip", "r") as z: z.extractall(".")
gradle_bin = os.path.abspath("gradle-8.5/bin/gradle")
os.chmod(gradle_bin, 0o755)
os.makedirs("app/src/main/java/com/ambitious/learning", exist_ok=True)
open("local.properties", "w").write("sdk.dir=" + sdk + "\n")
open("gradle.properties", "w").write("android.useAndroidX=true\norg.gradle.jvmargs=-Xmx2048m\n")
open("settings.gradle", "w").write('rootProject.name = "AmbitiousLearning"\ninclude ":app"\n')
open("build.gradle", "w").write('buildscript {\n  repositories { google(); mavenCentral() }\n  dependencies { classpath "com.android.tools.build:gradle:8.2.2" }\n}\nallprojects { repositories { google(); mavenCentral() } }\n')
open("app/build.gradle", "w").write('apply plugin: "com.android.application"\nandroid {\n  namespace "com.ambitious.learning"\n  compileSdk 34\n  defaultConfig {\n    applicationId "com.ambitious.learning"\n    minSdk 23\n    targetSdk 34\n    versionCode 1\n    versionName "1.0"\n  }\n}\n')
lt, gt = chr(60), chr(62)
manifest = "\n".join([
lt + '?xml version="1.0" encoding="utf-8"?' + gt,
lt + 'manifest xmlns:android="http://schemas.android.com/apk/res/android"' + gt,
'  ' + lt + 'uses-permission android:name="android.permission.INTERNET"/' + gt,
'  ' + lt + 'application android:label="Ambitious Learning" android:usesCleartextTraffic="true" android:theme="@android:style/Theme.NoTitleBar"' + gt,
'    ' + lt + 'activity android:name=".MainActivity" android:exported="true" android:configChanges="orientation|screenSize"' + gt,
'      ' + lt + 'intent-filter' + gt,
'        ' + lt + 'action android:name="android.intent.action.MAIN"/' + gt,
'        ' + lt + 'category android:name="android.intent.category.LAUNCHER"/' + gt,
'      ' + lt + '/intent-filter' + gt,
'    ' + lt + '/activity' + gt,
'  ' + lt + '/application' + gt,
lt + '/manifest' + gt
])
open("app/src/main/AndroidManifest.xml", "w").write(manifest)
java_lines = [
"package com.ambitious.learning;",
"import android.app.Activity;",
"import android.os.Bundle;",
"import android.view.WindowManager;",
"import android.webkit.CookieManager;",
"import android.webkit.WebSettings;",
"import android.webkit.WebView;",
"import android.webkit.WebViewClient;",
"public class MainActivity extends Activity {",
"  private WebView w;",
"  @Override protected void onCreate(Bundle b) {",
"    super.onCreate(b);",
"    getWindow().setFlags(WindowManager.LayoutParams.FLAG_SECURE, WindowManager.LayoutParams.FLAG_SECURE);",
"    w = new WebView(this); setContentView(w);",
"    WebSettings s = w.getSettings();",
"    s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true);",
"    s.setBuiltInZoomControls(true); s.setDisplayZoomControls(false);",
"    CookieManager.getInstance().setAcceptCookie(true);",
"    CookieManager.getInstance().setAcceptThirdPartyCookies(w, true);",
"    w.setWebViewClient(new WebViewClient());",
'    w.loadUrl("https://ambitious-learning.vercel.app");',
"  }",
"  @Override public void onBackPressed() {",
"    if (w.canGoBack()) w.goBack(); else super.onBackPressed();",
"  }",
"}"
]
open("app/src/main/java/com/ambitious/learning/MainActivity.java", "w").write("\n".join(java_lines))
subprocess.run([gradle_bin, "assembleDebug"], check=True)
shutil.copy("app/build/outputs/apk/debug/app-debug.apk", "Ambitious-Learning-Protected.apk")
subprocess.run(["git", "config", "user.name", "bot"], check=True)
subprocess.run(["git", "config", "user.email", "bot@github.com"], check=True)
subprocess.run(["git", "add", "Ambitious-Learning-Protected.apk"], check=True)
subprocess.run(["git", "commit", "-m", "Add Protected APK"], check=True)
subprocess.run(["git", "push"], check=True)
