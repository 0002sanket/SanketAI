import os

# 1. hud.html ko Direct Android Bridge se jodein (Bina localhost:8080 ke)
hud = open("app/src/main/python/hud.html").read()
bridge_js = """
<script>
// Direct Python-Android Bridge (No HTTP Server Needed!)
const _origFetch = window.fetch;
window.fetch = async function(url, opts) {
    if (typeof url === 'string') {
        if (url.startsWith('/ask')) {
            let q = decodeURIComponent(url.split('q=')[1] || '');
            let ans = window.SanketBridge.ask(q);
            return { text: async () => ans, json: async () => JSON.parse(ans) };
        }
        if (url === '/get_st') {
            let st = window.SanketBridge.getSettings();
            return { json: async () => JSON.parse(st), text: async () => st };
        }
        if (url === '/save_st') {
            window.SanketBridge.saveSettings(opts.body);
            return { text: async () => "OK" };
        }
    }
    return _origFetch(url, opts);
};
</script>
"""
if "SanketBridge" not in hud:
    hud = hud.replace("<head>", "<head>" + bridge_js)
open("app/src/main/python/hud.html", "w").write(hud)

# 2. bridge.py banayein jo seedha core.py se baat karega
open("app/src/main/python/bridge.py", "w").write('''import os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from core import ask_ai, load_plugins, TOOLS_MAP, get_st

def handle_ask(q):
    if "reload" in q.lower():
        load_plugins()
        return "Plugins reloaded, Sir!"
    return ask_ai(q)

def handle_get_st():
    d = get_st()
    d["tools"] = list(TOOLS_MAP.keys())
    return json.dumps(d)

def handle_save_st(body):
    with open("settings.json", "w") as f:
        f.write(body)
    return "OK"

def get_html():
    return open("hud.html", "r", encoding="utf-8").read()
''')

# 3. MainActivity.java mein Direct WebView + TTS + Native Bridge lagayein
open("app/src/main/java/com/sanket/ai/MainActivity.java", "w").write('''package com.sanket.ai;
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
}''')
print("DIRECT BRIDGE READY!")
