---
title: "Google Street View API 靜態街景圖"
---

# Google Street View API 靜態街景圖

與 Google Static Map API 相同，[Google 街景圖也有API](https://developers.google.com/maps/documentation/streetview/?hl=zh-TW)可以透過 url 來呼叫，例如台北車站新光三越：

[https://maps.googleapis.com/maps/api/streetview?size=320x400&amp;location=25.046655,121.515012&amp;fov=90&amp;heading=120&amp;pitch=10](https://maps.googleapis.com/maps/api/streetview?size=320x400&location=25.046655,121.515012&fov=90&heading=120&pitch=10)

來看一個整合性的範例吧，地點選單可以選擇四個地點[健行科大、桃園火車站、大溪老街、中壢火車站]，這是替換掉 Google Static Map 中的 center 參數，也就說您得先在 Google Map 上找到這四個地點的座標。

請參考[WebView結合GoogleMap](/maps-data/webviewer元件結合googlemap) 這篇教學喔

![](/images/bea01e61dcd91ac7.jpg)

![](/images/adae6de287d45a9e.png)

參數說明如下: 

- size=320x400 - 圖檔尺寸
- `location=25.046655`,121.515012 - 座標(緯度,經度). 
- fov=90 - field of view 視野. 90度相當於人眼視角, &gt;90 為廣角效果, &lt;90 為望遠效果
- `heading=120` - 指向, 0~359, 請注意 0 不一定代表正北方
- `pitch=10` - 俯仰角 -90 (向下看地板) ~ 90 (向上看天空）

台北101

[https://maps.googleapis.com/maps/api/streetview?size=800x800&amp;location=25.033001,121.563360&amp;fov=90&amp;heading=90&amp;pitch=30](https://maps.googleapis.com/maps/api/streetview?size=800x800&location=25.033001,121.563360&fov=90&heading=90&pitch=30)

顯示模式則可以選擇[街道圖、衛星圖、混合圖]，這是替換掉 Google Static Map 中的 maptype 參數。本範例感謝健行科大資管系吳同學提供

![](/images/ca4ce008339f6aae.jpg)

![](/images/d7de01454e095953.png)

![](/images/675b7f225d51dd43.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1s7mRnzs15bK0MB9_kc8e2621d26yRz5D)
:::
