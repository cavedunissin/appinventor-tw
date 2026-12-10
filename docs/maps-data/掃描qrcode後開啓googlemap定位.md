---
title: "掃描QRCode後開啓GoogleMap定位"
---

# 掃描QRCode後開啓GoogleMap定位

使用 `BarcodeScanner`元件呼叫預先安裝的條碼掃瞄程式，條碼內容是地理座標格式（geo:緯度,  經度)。掃瞄完成之後跳轉到Google Map並根據座標將畫面置中。程式原始碼於本頁最下方。

![](/images/207e8b39c7957153.png)

![](/images/dd57dc8c63bb50e5.png)

台北101（25.033408, 121.564099）           埃及古夫金字塔（29.977712, 31.132604）

程式主畫面，只有一個按鈕，按下之後會呼叫預先安裝的條碼掃瞄程式。（建議安裝[ZXing的條碼掃描器](https://play.google.com/store/apps/details?id=com.google.zxing.client.android#?t=W251bGwsMSwxLDIxMiwiY29tLmdvb2dsZS56eGluZy5jbGllbnQuYW5kcm9pZCJd)）

![](/images/5d8636665bac58b2.png)

![](/images/b5371015d2f3e2a8.png)

掃瞄畫面

![](/images/d2065bc90e80096b.png)

![](/images/0c90d1e6bdf9d907.png)

掃瞄完成之後，顯示一個對話視窗來詢問是否要跳轉到Google Map畫面。當程式會有類似這樣的大動作時，建議使用多一個對話視窗來詢問使用者，避免操作手機時誤觸導致不希望的結果。

![](/images/2ca2a78bbe67fd05.png)

![](/images/bca9fedd9820bc2f.png)

（點左圖可看大圖）  

在`Notifier.Afterchoosing`事件中，如果使用者點選（choice）為 `OK`，則將條碼掃瞄結果（就是座標啦~）設定為`ActivityStarter`元件的`DataUri`內容之後，啟動Activity（Google Map

![](/images/f7387f308f651622.png)

順利定位到埃及金字塔與台北101囉！

![](/images/60565e0894329751.png)

![](/images/62abb66681c90f93.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/182MG6v6aprB7evWrlpQZLe8RveMGwAg3)
:::
