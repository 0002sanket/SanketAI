package com.sanket.ai;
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
}