---
title: "百度地圖 SDK - 靜態地圖 static map"
---

# 百度地圖 SDK - 靜態地圖 static map

百度有地圖、定位、導航與全景地圖SDK可運用。鑰使用以上服務的話要申請金曜，這件事對於初學者來說有點麻煩，且在 App Inventor 中幾乎是做不到。所以我們改用靜態地圖來繞過去。

本文將說明如何使用百度靜態地圖API 搭配手機上的 Location Sensor 來更新地圖。

詳細的 API 參數說明 [https://developer.baidu.com/map/index.php?title=static/static-1](https://developer.baidu.com/map/index.php?title=static/static-1)

也請回顧我們 Google Map 相關的應用

- [QRCode結合GoogleMap](https://www.appinventor.tw/barcode_gmap)
- [WebView結合GoogleMap](https://www.appinventor.tw/webviewer_googlemap)
- [WebViewer元件結合GoogleMap V2](https://www.appinventor.tw/webviewer_googlemap2)
- [Google Map路徑規劃](https://www.appinventor.tw/gmap_route)

延伸閱讀：[百度全景靜態圖 API](https://developer.baidu.com/map/index.php?title=viewstatic)

用百度地圖來看看  CAVEDU 大本營，不過座標和 Google Map 不太一樣，用 Google Map 查到的座標在百度地圖上有差一點，想想也是正常的啦

[https://api.map.baidu.com/staticimage?center=121.514743,25.033651&amp;width=500&amp;height=500&amp;zoom=18](https://api.map.baidu.com/staticimage?center=121.514743,25.033651&width=500&height=500&zoom=18)

程式說明：

Designer 頁面：很簡單，只有 `Button`、`WebViewer` 與 `LocationSensor` 而已

![](/images/00dbc98e83a5272f.png)

![](/images/cf4b883ed7453f15.png)

Blocks：

宣告一個副程式方便管理更新地圖的作業。會把當下的座標顯示在 `Screen` 的狀態列，也會呼叫 `WebViewer` 來更新畫面

![](/images/ef86ef296ab2a6ca.png)

來看看北京水立方！

觸發的事件有兩種：按鈕強制更新與 `LocationSensor` 自動更新(60秒) ，不建議太頻繁更新不燃手機會很耗電喔

![](/images/a64e0a1804ed0b56.png)

![](/images/6faafe1eae05210f.png)

執行畫面：

當然要加個大頭針也是沒問題的

[https://api.map.baidu.com/staticimage?center=116.395479,39.99904&amp;width=400&amp;height=400&amp;zoom=17&amp;markers=116.395479,39.99904](https://api.map.baidu.com/staticimage?center=116.395479,39.99904&width=400&height=400&zoom=17&markers=116.395479,39.99904)

![](/images/561b6bcad68b07ce.png)

![](/images/8e9b08a2225844f2.png)

路徑

[https://api.map.baidu.com/staticimage?center=116.395479,39.99904&amp;width=400&amp;height=400&amp;zoom=17&amp;markers=116.395479,39.99904&amp;paths=116.395479,39.99904;116.395509,39.99754&amp;pathStyles=0xff0000,5,1](https://api.map.baidu.com/staticimage?center=116.395479,39.99904&width=400&height=400&zoom=17&markers=116.395479,39.99904&paths=116.395479,39.99904;116.395509,39.99754&pathStyles=0xff0000,5,1)

![](/images/0cc876c8d82daf43.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1ej_3vKgG4xoc6md-inpysb674n0MmABR)
:::
