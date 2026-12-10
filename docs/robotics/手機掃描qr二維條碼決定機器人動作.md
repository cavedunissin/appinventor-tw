---
title: "手機掃描QR二維條碼決定機器人動作"
---

# 手機掃描QR二維條碼決定機器人動作

使用App Inventor上的Barcode Scanner元件來掃描二維條碼，機器人會根據條碼內容來前進、後退或左右轉。程式原始碼在[檔案庫](/getting-started/檔案庫)或本頁面最下方。

以下的條碼內容為 "B,50,10,C,50,10", 依序代表"B馬達以電力50正轉10公分" 以及"C馬達以電力50正轉10公分"，即代表機器人以電力50前進10公分。

您可由[ZXING的條碼產生網站](https://zxing.appspot.com/generator/) 來產生各種不同的二維條碼唷！

![](/images/93a195b08ffcd20e.png)

注意：App Inventor實際上是呼叫手機上預先安裝的條碼掃描程式，只要是具備二維條碼掃描功能的程式都可以。或由[此頁面](https://play.google.com/store/apps/details?id=com.google.zxing.client.android&feature=search_result#?t=W251bGwsMSwxLDEsImNvbS5nb29nbGUuenhpbmcuY2xpZW50LmFuZHJvaWQiXQ..)下載。

Designer頁面相當簡單，按下Scan按鈕會開啟條碼掃瞄程式，掃瞄完畢之後按下Go按鈕機器人就會根據掃描結果來運動。

![](/images/d8215fd6ed12635e.png)

在`BarcodeScanner.AfterScan`事件中，我們將掃描結果以逗號來切開，也就是一個內容為[B,50,10,C,50,10]的清單，編號由1到6。

![](/images/d7a9428c602914b4.png)

按下Go按鈕之後，會呼要NxtDriveForward指令，將先前拆出來的清單內容第1、2、3項指定為`sensorPort`(A)、power(50)、distance(10)。

![](/images/0da1897dc62fd264.png)

![](/images/4e994cb0c49ad88a.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/11772AXvxT0yPcBfQWXpWmHRL5n5uceqT)
:::
