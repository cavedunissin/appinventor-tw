---
title: "取得 Mediatek Cloud Sandbox 的資料點 (JSON)"
---

# 取得 Mediatek Cloud Sandbox 的資料點 (JSON)

本篇教學要告訴您如何使用AppInventor web元件取得 [Mediatek Cloud Sandbox](https://mcs.mediatek.com) 上指定 test device 下 data channel 的最新一筆資料點( data point)。

首先，您的MCS test device 上必須要有個什麼資料，並且把這個 `test` device 設為 public，否則將無法取得資料。

來看看 App Inventor 的執行畫面吧，基本上就是使用 `Web` 元件的 JsonTextDecode 方法去把 JSON 網頁轉成 list 之後，搭配 slect list item 指令去一直拆拆拆就可以得到結果了~   aia 檔請由本頁面最下方下載

1. 點選[更新資料] 按鈕之後可以看到本次 request 所有資料，這還是 JSON text 尚未轉成 list 。

![](/images/a0bad242e5bd7e9c.png)

![](/images/0643f5f70729cb2c.png)

這是我的 test device 設為public 之後的畫面，其中 DCT60FBv 就是 `deviceID`。連結：[http://mcs.mediatek.com/public/devices/DCT60FBv](http://mcs.mediatek.com/public/devices/DCT60FBv)

以我的 test device 來說，有這些 data channel：

- Controller : `LED_CONTROL` (控制D13 LED亮滅)
- Display：

  - LED (檢視 D13 腳位狀態)
  - `Longitude`(經度)
  - `Latitude`(緯度)
  - GPS (嵌入式 Google Map)

但在 public device 上只能看到這樣的畫面，也就是只有顯示器型態的 data channel，換言之，您無法透過 public 的 test device 來控制您的開發板。

在點選 [檢視資料清單] 這個 listpicker 之前就已經把資料格式轉好了，可以看到如下結果：

![](/images/ecaba1c2e604c4a6.png)

![](/images/51842ad9b4b5386b.png)

根據 MCS 的 API 說明，取得最新一筆資料點的語法如下，會直接回傳 JSON 的資料格式，如此一來就可以用 App Inventor 的 `Web` Component 搭配 JsonTextDecode  方法幫我們轉成陣列，這樣就方便多啦！

以下語法是取得 DCT60FBv 這個 tst device 下的 longitude 這個 data channel 下的最新一筆資料點，由下圖可看到就是 121.2214

[https://api.mediatek.com/mcs/v2/devices/DCT60FBv/datachannels/longitude/datapoints](https://api.mediatek.com/mcs/v2/devices/DCT60FBv/datachannels/longitude/datapoints)

點選第三個元素之後就可以看到成功取得 longitude 這個 data channel 下的最新一筆資料點了，您也來試試看吧！

![](/images/8d3871f9481eeee5.png)

![](/images/c403009e7ef0a541.png)

也可以加入 ?`limit=x` 來取得最新x筆資料：

[https://api.mediatek.com/mcs/v2/devices/DCT60FBv/datachannels/longitude/datapoints?limit=100](https://api.mediatek.com/mcs/v2/devices/DCT60FBv/datachannels/longitude/datapoints?limit=100)

如果用 jsoneditoronline.org 這類型的 JSON 檢視網站來看的話，您會對MCS 資料點的格式更清楚喔

![](/images/b40180cff337b891.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1sqI-em5JkqBDIy1H9bcJYPZghTu5JFsn)
:::
