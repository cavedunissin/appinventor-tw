---
title: "互動式餐點抉擇裝置 Android / App Inventor"
---

# 互動式餐點抉擇裝置 Android / App Inventor

作品介紹  作者：淡江大學   陳映華（CAVEDU 教育團隊講師）

由Andriod手機為主要控制端，藉由藍芽與Arduino連結控制選項。

而主要的資料庫則是放在Arduino端並且使用LCD 2x16A顯示。

在手機端會以簡單明瞭的幾個方塊表示按鈕，例如：早餐、午餐、晚餐。

硬體設備

1.  JY-MCU藍芽

2.  利基科技Ozone

3.  Android智慧型手機

4.  LCD 2x16A

注意事項

第一是電源千萬不可接錯，不然藍芽模組可能會壞掉。

第二是 Arduino 的 RXD 要接藍芽模組的 TXD，而 Arduino 的 TXD 要接藍芽模組的 RXD。

在Leonardo arduino板上， 並非所有腳位都可以接收訊號(RX)。僅 8, 9, 10, 11, 14 (MISO), 15 (SCK), 16 (MOSI)。

無法更改為接收腳位(RX)，其實是那些腳位並不支援更改為接收腳位。

![](/images/bd0e20236cb215b4.jpg)

![](/images/b9de563b5cacbb6d.jpg)

![](/images/dce8d4a5d5a87c4c.jpg)

▲硬體設備

![](/images/0ea760fca973bfcf.png)

![](/images/bb6b49d4fef89997.png)

▲App Inventer程式碼

Arduino 端程式碼請於本頁最下方下載

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1jLai5tBBIyPbDDLzigMk2j0MRdmvqcJZ)
:::
