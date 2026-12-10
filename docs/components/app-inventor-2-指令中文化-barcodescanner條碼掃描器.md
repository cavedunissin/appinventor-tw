---
title: "App Inventor 2 指令中文化 BarcodeScanner條碼掃描器"
---

# App Inventor 2 指令中文化 BarcodeScanner條碼掃描器

`BarcodeScanner`條碼掃描器

`BarcodeScanner`為一非可視元件，它可啟動手機的照相機來讀取一維條碼或二維條碼 (QR碼）。在使用該元件之前，必須先在您的手機上安裝 ZXing 或其他條碼掃描器軟體，此類應用程式絕大部分都是免費的。

屬性

Result 

`BarcodeScanner.Result` : 掃描成功後回傳的字串結果。

本屬性在 AfterScan 事件完成後就可存取。掃描結果也可在Block Editor中來取得。

事件

AfterScan(text result) 

when `BarcodeScanner.AfterScan` : 掃描結束後呼叫本事件。

![](/images/2e4b653b8e7492ac.png)

![](/images/6267ef57dadd0aa3.png)

方法

DoScan()

`BarcodeScanner.DoScan` : 開始掃描。

![](/images/a26de177bd99294b.png)
