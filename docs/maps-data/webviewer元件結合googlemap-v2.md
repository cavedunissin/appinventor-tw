---
title: "WebViewer元件結合GoogleMap V2"
---

# WebViewer元件結合GoogleMap V2

#### 本範例延續「[WebViewer元件結合GoogleMap](https://www.appinventor.tw/webviewer_googlemap)」範例，成為一個完整的Google Map 應用。

搭配最近App Inventor 新增的[ Slider 元件](https://www.appinventor.tw/slidercolor)，來放大縮小地圖比例。

Designer 頁面的主要元件有`WebViewer`、各功能的按鈕以及一個`Slider`，為了能取得自身的位置，也使用了`LocationSensor`元件。

![](/images/838cd9253820ed40.png)

程式一開始時，先載入以下畫面([https://maps.google.com/maps/api/staticmap?center=25.03091,121.50437&amp;zoom=18&amp;size=320x320&amp;maptype=roadmap&amp;markers=color:blue%7Clabel:C%7C25.03091,121.50437&amp;sensor=false](https://maps.google.com/maps/api/staticmap?center=25.03091,121.50437&zoom=18&size=320x320&maptype=roadmap&markers=color:blue%7Clabel:C%7C25.03091,121.50437&sensor=false)) 這裡是CAVE 的大本營唷！

![](/images/93d532ffa006c78f.png)

相關的變數宣告都在這

![](/images/cfbc2e06cac9e419.png)

本程式在的關鍵在於 `updateMap` 副程式，您可以看到就是把更新後的各文字內容更新之後，再呼叫`WebViewer`元件來重新載入畫面。

![](/images/71cb11b42ba14e7f.png)

`Slider` 元件被拖動時，我們把他的 thumbvalue 切成四等分，分別去改動地圖的 zoom 為10, 13, 17, 20。

![](/images/3574589270da40e7.png)

不同的地理座標按鈕會更新 gps 的變數內容，再傳入 `updateMap` 副程式。TP101、CKS、SunMoon 等變數內容都是經緯度座標

![](/images/b648b0de6ba369ba.png)

檢視模式也是一樣的概念，只是更新的變數為 maptype。

![](/images/9fd1eb5d19290abd.png)

以下是執行畫面

1. 自由廣場、衛星圖      2. 台北101、混合圖       3. 日月潭、混合圖

![](/images/9dfbb378cdb4a74b.png)

![](/images/2bcefe57087824b6.png)

![](/images/e1bbf6055453ddf6.png)

4. 我的位置、街道圖     5. 我的位置、混合圖      5. 我的位置、混合圖（zoom13）

![](/images/e3e7439df8583e28.png)

![](/images/3a0111d7141d8060.png)

![](/images/98ccebf962ca6796.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1QtfDsLz73sMS7x-058eEfSrAPlb_knYz)
:::
