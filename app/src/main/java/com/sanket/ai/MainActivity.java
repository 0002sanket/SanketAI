package com.sanket.ai;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.*;
import android.Manifest;
import java.net.Socket;
import com.chaquo.python.Python;
import com.chaquo.python.android.AndroidPlatform;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO, Manifest.permission.CAMERA, Manifest.permission.CALL_PHONE}, 1);
        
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
        wv.loadData("<body style='background:#050a14;color:#00f3ff;display:flex;justify-content:center;align-items:center;height:100vh;font-family:sans-serif;'><h2>INITIALIZING SANKET AI...</h2></body>", "text/html", "UTF-8");

        new Thread(() -> {
            try {
                if (!Python.isStarted()) { Python.start(new AndroidPlatform(this)); }
                Python.getInstance().getModule("app");
            } catch (Exception e) {
                final String err = e.toString();
                runOnUiThread(() -> wv.loadData("<body style='background:#000;color:#ff4444;padding:20px;'><h3>Error:</h3><pre>" + err + "</pre></body>", "text/html", "UTF-8"));
            }
        }).start();

        new Thread(() -> {
            for (int i = 0; i < 30; i++) {
                try (Socket s = new Socket("127.0.0.1", 8080)) {
                    runOnUiThread(() -> wv.loadUrl("http://127.0.0.1:8080"));
                    return;
                } catch (Exception ignored) {
                    try { Thread.sleep(500); } catch (Exception ignored2) {}
                }
            }
        }).start();
    }
}
