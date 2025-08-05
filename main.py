from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from android import mActivity
from jnius import autoclass

WebView = autoclass('android.webkit.WebView')
WebViewClient = autoclass('android.webkit.WebViewClient')

class WebViewApp(App):
    def build(self):
        box = BoxLayout()
        webview = WebView(mActivity)
        webview.getSettings().setJavaScriptEnabled(True)
        webview.setWebViewClient(WebViewClient())
        webview.loadUrl("file:///sdcard/index.html")
        mActivity.setContentView(webview)
        return box

if __name__ == '__main__':
    WebViewApp().run()