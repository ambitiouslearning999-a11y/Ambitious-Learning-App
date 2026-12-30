import glob, os, shutil, subprocess, urllib.request, zipfile
j17 = next(iter(glob.glob("/usr/lib/jvm/17")), os.environ.get("JAVA_HOME_17_X64", ""))
os.environ["JAVA_HOME"] = j17 or os.environ.get("JAVA_HOME", "")
os.environ["PATH"] = (os.path.join(j17, "bin") + ":" if j17 else "") + os.environ.get("PATH", "")
sdk = os.environ.get("ANDROID_HOME") or "/usr/local/lib/android/sdk"
os.makedirs(os.path.join(sdk, "licenses"), exist_ok=True)
open(os.path.join(sdk, "licenses", "android-sdk-license"), "w").write("\n24333f8a63b6825ea9c5514f83c2829b004d1fee\n")
sdkman = os.path.join(sdk, "cmdline-tools", "latest", "bin", "sdkmanager")
if os.path.exists(sdkman): subprocess.run([sdkman, "platforms;android-34", "build-tools;34.0.0"], input=b"y\ny\ny\ny\n", check=False)
urllib.request.urlretrieve("https://services.gradle.org/distributions/gradle-8.5-bin.zip", "gradle.zip")
with zipfile.ZipFile("gradle.zip", "r") as z: z.extractall(".")
gradle_bin = os.path.abspath("gradle-8.5/bin/gradle")
os.chmod(gradle_bin, 0o755)
os.makedirs("app/src/main/java/com/ambitious/learning", exist_ok=True)
os.makedirs("app/src/main/res/drawable-nodpi", exist_ok=True)
shutil.copy("logo.jpeg", "app/src/main/res/drawable-nodpi/app_logo.jpeg")
shutil.copy("splash.jpeg", "app/src/main/res/drawable-nodpi/app_splash.jpeg")
open("local.properties", "w").write("sdk.dir=" + sdk + "\n")
open("gradle.properties", "w").write("android.useAndroidX=true\norg.gradle.jvmargs=-Xmx2048m\n")
open("settings.gradle", "w").write('rootProject.name = "AmbitiousLearning"\ninclude ":app"\n')
open("build.gradle", "w").write('buildscript {\n  repositories { google(); mavenCentral() }\n  dependencies { classpath "com.android.tools.build:gradle:8.2.2" }\n}\nallprojects { repositories { google(); mavenCentral() } }\n')
open("app/build.gradle", "w").write('apply plugin: "com.android.application"\nandroid {\n  namespace "com.ambitious.learning"\n  compileSdk 34\n  defaultConfig {\n    applicationId "com.ambitious.learning"\n    minSdk 23\n    targetSdk 34\n    versionCode 9\n    versionName "9.0"\n  }\n  aaptOptions { cruncherEnabled = false }\n}\n')
lt, gt = chr(60), chr(62)
open("app/src/main/AndroidManifest.xml", "w").write(f'{lt}?xml version="1.0" encoding="utf-8"?{gt}{lt}manifest xmlns:android="http://schemas.android.com/apk/res/android"{gt}{lt}uses-permission android:name="android.permission.INTERNET"/{gt}{lt}uses-permission android:name="android.permission.USE_BIOMETRIC"/{gt}{lt}application android:label="Ambitious Learning" android:icon="@drawable/app_logo" android:usesCleartextTraffic="true" android:theme="@android:style/Theme.NoTitleBar"{gt}{lt}activity android:name=".MainActivity" android:exported="true" android:configChanges="orientation|screenSize"{gt}{lt}intent-filter{gt}{lt}action android:name="android.intent.action.MAIN"/{gt}{lt}category android:name="android.intent.category.LAUNCHER"/{gt}{lt}/intent-filter{gt}{lt}/activity{gt}{lt}/application{gt}{lt}/manifest{gt}')
java = '''package com.ambitious.learning;
import android.app.Activity;
import android.app.AlertDialog;
import android.app.KeyguardManager;
import android.content.DialogInterface;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.res.ColorStateList;
import android.graphics.Color;
import android.os.Bundle;
import android.os.Handler;
import android.view.Gravity;
import android.webkit.CookieManager;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;
import android.widget.Toast;
public class MainActivity extends Activity {
WebView w; boolean ok=false;
protected void onCreate(Bundle b) {
super.onCreate(b); getWindow().setFlags(8192,8192);
FrameLayout r=new FrameLayout(this); r.setBackgroundColor(Color.parseColor("#061038"));
ImageView bg=new ImageView(this); bg.setImageResource(R.drawable.app_splash); bg.setScaleType(ImageView.ScaleType.CENTER_CROP); r.addView(bg,new FrameLayout.LayoutParams(-1,-1));
LinearLayout lb=new LinearLayout(this); lb.setGravity(Gravity.CENTER);
ProgressBar pb=new ProgressBar(this); pb.setIndeterminateTintList(ColorStateList.valueOf(Color.parseColor("#FACC15"))); lb.addView(pb,new LinearLayout.LayoutParams(54,54));
TextView tv=new TextView(this); tv.setText("  Loading..."); tv.setTextColor(Color.parseColor("#FACC15")); tv.setTextSize(15); lb.addView(tv);
FrameLayout.LayoutParams fp=new FrameLayout.LayoutParams(-2,-2); fp.gravity=Gravity.BOTTOM|Gravity.CENTER_HORIZONTAL; fp.bottomMargin=90; r.addView(lb,fp); setContentView(r);
w=new WebView(this); WebSettings s=w.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setBuiltInZoomControls(true); s.setDisplayZoomControls(false);
CookieManager.getInstance().setAcceptCookie(true); CookieManager.getInstance().setAcceptThirdPartyCookies(w,true); w.setWebViewClient(new WebViewClient()); w.loadUrl("https://ambitious-learning.vercel.app");
new Handler().postDelayed(new Runnable(){public void run(){lock();}},3200);
}
void lock(){
KeyguardManager km=(KeyguardManager)getSystemService(KEYGUARD_SERVICE);
if(km!=null && km.isKeyguardSecure()){ Intent i=km.createConfirmDeviceCredentialIntent("Ambitious Learning Lock","Unlock with Fingerprint or Screen Lock"); if(i!=null){startActivityForResult(i,101);return;} }
pin();
}
void pin(){
final SharedPreferences sp=getSharedPreferences("al",0); final String p=sp.getString("p","");
final EditText et=new EditText(this); et.setInputType(18); et.setGravity(Gravity.CENTER); et.setHint("4-Digit PIN");
new AlertDialog.Builder(this).setTitle(p.isEmpty()?"Create 4-Digit App PIN":"Enter 4-Digit App PIN").setView(et).setCancelable(false)
.setPositiveButton("Unlock",new DialogInterface.OnClickListener(){public void onClick(DialogInterface d,int x){
String v=et.getText().toString().trim();
if(p.isEmpty()){ if(v.length()==4){sp.edit().putString("p",v).apply();go();}else{Toast.makeText(MainActivity.this,"Enter 4 digits",Toast.LENGTH_SHORT).show();pin();} }
else{ if(v.equals(p))go(); else{Toast.makeText(MainActivity.this,"Wrong PIN",Toast.LENGTH_SHORT).show();pin();} }
}}).setNegativeButton("Exit",new DialogInterface.OnClickListener(){public void onClick(DialogInterface d,int x){finish();}}).show();
}
void go(){ ok=true; setContentView(w); }
protected void onActivityResult(int q,int r,Intent d){ if(q==101&&r==RESULT_OK)go(); else{Toast.makeText(this,"Unlock Required",Toast.LENGTH_SHORT).show();finish();} }
public void onBackPressed(){ if(ok&&w.canGoBack())w.goBack(); else super.onBackPressed(); }
}'''
open("app/src/main/java/com/ambitious/learning/MainActivity.java", "w").write(java)
subprocess.run([gradle_bin, "assembleDebug"], check=True)
shutil.copy("app/build/outputs/apk/debug/app-debug.apk", "Ambitious-Learning-Protected.apk")
subprocess.run(["git", "config", "user.name", "bot"], check=True)
subprocess.run(["git", "config", "user.email", "bot@github.com"], check=True)
subprocess.run(["git", "add", "Ambitious-Learning-Protected.apk"], check=True)
subprocess.run(["git", "commit", "-m", "Release v9.0 Star-Free Lossless Branded App"], check=True)
subprocess.run(["git", "push"], check=True)
