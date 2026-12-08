package com.sanket.ai;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.*;
import android.Manifest;
import android.speech.tts.TextToSpeech;
import java.util.Locale;
import org.json.JSONObject;
import com.chaquo.python.Python;
import com.chaquo.python.PyObject;
import com.chaquo.python.android.AndroidPlatform;

public class MainActivity extends Activity {
    TextToSpeech tts;
    PyObject bridgeMod;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO, Manifest.permission.CAMERA, Manifest.permission.CALL_PHONE}, 1);
        
        tts = new TextToSpeech(this, status -> {
            if (status == TextToSpeech.SUCCESS) { tts.setLanguage(Locale.US); }
        });

        if (!Python.isStarted()) { Python.start(new AndroidPlatform(this)); }
        bridgeMod = Python.getInstance().getModule("bridge");

        WebView wv = new WebView(this);
        WebSettings ws = wv.getSettings();
        ws.setJavaScriptEnabled(true);
        ws.setDomStorageEnabled(true);
        ws.setMediaPlaybackRequiresUserGesture(false);
        wv.addJavascriptInterface(new Object() {
            @JavascriptInterface
            public String ask(String q) {
                String ans = bridgeMod.callAttr("handle_ask", q).toString();
                try {
                    String st = bridgeMod.callAttr("handle_get_st").toString();
                    if (new JSONObject(st).optBoolean("tts", true) && tts != null) {
                        tts.speak(ans.replace("*", " "), TextToSpeech.QUEUE_FLUSH, null, null);
                    }
                } catch (Exception ignored) {}
                return ans;
            }
            @JavascriptInterface
            public String getSettings() {
                return bridgeMod.callAttr("handle_get_st").toString();
            }
            @JavascriptInterface
            public void saveSettings(String body) {
                bridgeMod.callAttr("handle_save_st", body);
            }
        }, "SanketBridge");

        wv.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(PermissionRequest request) { request.grant(request.getResources()); }
        });
        setContentView(wv);
        String html = bridgeMod.callAttr("get_html").toString();
        wv.loadDataWithBaseURL("https://sanket.ai", html, "text/html", "UTF-8", null);
    }
}