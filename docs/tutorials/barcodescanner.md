---
title: "barcodescanner"
---

# barcodescanner

`BarcodeScanner` 元件會呼叫Android裝置上的條碼掃描程式進行掃描。請先用您的Android裝置到 Android Market 下載任何一款條碼掃描程式。

`BarcodeScanner`元件可以掃描一維與二維條碼，其中二維條碼又稱為QR Code，可包含較大的資訊量且可指定為URL, 文字, 電話號碼與簡訊等，並藉此啟動對應的應用程式。例如URL可啓動瀏覽器，電話號碼與簡訊則可儲存至通訊錄或直接撥號發送等等。您也可以在https://qrcode.kaywa.com/ 網站中自行產生QR Code，於上課中讓同學或機器人掃描條碼後進行類似的闖關遊戲，是不是很好玩呢？

![](/images/5da16f7a92386366.png)

編寫程式相當簡單，我們使用一個按鈕來觸發`BarcodeScanner`進行掃瞄（DoScan），掃描完（AfterScan事件）之後會將掃瞄結果（result）顯示在標籤上。

![](/images/a5769bdc416bbb19.png)

以下是個QR Code，快點來掃描看看吧！

![](/images/26906d9d47b6cd46.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1abNYb4_lQnkrIFotKQ0fHSTikuTVYLdr)
:::
