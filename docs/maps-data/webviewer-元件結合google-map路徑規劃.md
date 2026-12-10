---
title: "WebViewer 元件結合Google Map路徑規劃"
---

# WebViewer 元件結合Google Map路徑規劃

![](/images/e029a3d04b5f31f0.jpg)

來來來，今天的`WebViewer` 元件結合Google Map教學內容是路徑規劃，輸入起點座標與終點座標之後，送出給GoogleMap取得路徑規劃，並呈現在App Inventor的`WebViewer`元件上。

整個程式就這麼簡單！點選下列連結來從台北101 走到 中正紀念堂吧。

[https://maps.google.com/maps?saddr=25.033408,121.564099&amp;daddr=25.034712,121.522041](https://maps.google.com/maps?saddr=25.033408,121.564099&daddr=25.034712,121.522041)

重點就在於這兩個參數：

saddr ： 起點座標

daddr：終點座標

以上兩個參數我們使用`TextBox1`與`TextBox2`的內容來取代就可以了。在點擊「前往」按鈕之後，使用`WebViewer` 元件的 GoToUrl 指令來載入這個超連結。

![](/images/863b4331d3c492f2.jpg)

首先會收到Google Map的路徑規劃結果

![](/images/21f57ff1968f5bc2.jpg)

接下來就開始走囉

點選下面的箭頭可以看分段的路徑，還可以放大縮小（觸控縮放也可以）

![](/images/365b4c82776f68fa.jpg)
