import os, shutil

dirs = [".github/workflows", "app/src/main/java/com/sanket/ai", "app/src/main/python", "app/src/main/res/values"]
for d in dirs: os.makedirs(d, exist_ok=True)

src = os.path.expanduser("~/jarvis_friday")
for f in ["app.py", "core.py", "config.py", "settings.json", "hud.html", "manifest.json"]:
    if os.path.exists(f"{src}/{f}"): shutil.copy(f"{src}/{f}", f"app/src/main/python/{f}")

if os.path.exists(f"{src}/plugins"):
    shutil.copytree(f"{src}/plugins", "app/src/main/python/plugins", dirs_exist_ok=True)

app_code = open("app/src/main/python/app.py").read()
open("app/src/main/python/app.py", "w").write("import os\nos.chdir(os.path.dirname(os.path.abspath(__file__)))\n" + app_code)

open("app/src/main/res/values/strings.xml", "w").write('<resources><string name="app_name">Sanket AI</string></resources>')

open("app/src/main/AndroidManifest.xml", "w").write('''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://android.com" package="com.sanket.ai">
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.FLASHLIGHT" />
    <uses-permission android:name="android.permission.VIBRATE" />
    <uses-permission android:name="android.permission.CALL_PHONE" />
    <application android:label="@string/app_name" android:usesCleartextTraffic="true" android:theme="@android:style/Theme.NoTitleBar.Fullscreen">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>''')

open("app/src/main/java/com/sanket/ai/MainActivity.java", "w").write('''package com.sanket.ai;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.*;
import android.Manifest;
import com.chaquo.python.Python;
import com.chaquo.python.android.AndroidPlatform;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO, Manifest.permission.CAMERA, Manifest.permission.CALL_PHONE}, 1);
        if (!Python.isStarted()) { Python.start(new AndroidPlatform(this)); }
        new Thread(() -> {
            try { Python.getInstance().getModule("app"); } catch (Exception e) { e.printStackTrace(); }
        }).start();
        WebView wv = new WebView(this);
        WebSettings ws = wv.getSettings();
        ws.setJavaScriptEnabled(true);
        ws.setDomStorageEnabled(true);
        ws.setMediaPlaybackRequiresUserGesture(false);
        wv.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(PermissionRequest request) { request.grant(request.getResources()); }
        });
        setContentView(wv);
        wv.postDelayed(() -> wv.loadUrl("http://127.0.0.1:8080"), 2000);
    }
}''')

open("settings.gradle", "w").write('''pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal(); maven { url "https://chaquo.com" } } }
dependencyResolutionManagement { repositories { google(); mavenCentral(); maven { url "https://chaquo.com" } } }
rootProject.name = "SanketAI"
include ':app' ''')

open("build.gradle", "w").write('''plugins {
    id 'com.android.application' version '8.1.0' apply false
    id 'com.chaquo.python' version '15.0.1' apply false
}''')

open("app/build.gradle", "w").write('''plugins {
    id 'com.android.application'
    id 'com.chaquo.python'
}
android {
    namespace 'com.sanket.ai'
    compileSdk 34
    defaultConfig {
        applicationId "com.sanket.ai"
        minSdk 24
        targetSdk 34
        versionCode 1
        versionName "1.0"
        ndk { abiFilters "arm64-v8a", "armeabi-v7a" }
        python { pip { install "requests" } }
    }
}''')

open(".github/workflows/build.yml", "w").write('''name: Build Sanket AI APK
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with: { distribution: 'temurin', java-version: '17' }
      - name: Setup Gradle
        uses: gradle/actions/setup-gradle@v3
        with: { gradle-version: '8.2' }
      - name: Build Debug APK
        run: gradle assembleDebug
      - name: Upload Sanket AI APK
        uses: actions/upload-artifact@v4
        with:
          name: Sanket-AI-Standalone-APK
          path: app/build/outputs/apk/debug/app-debug.apk
''')
print("PACKED OK!")
