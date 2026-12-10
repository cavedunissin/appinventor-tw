---
title: "Tinydb - 寫入姓名學號電話"
---

# Tinydb - 寫入姓名學號電話

本範例是介紹 App Inventor 中的本機端資料庫元件 `TinyDB`，相當於 Android 的[ SQLite](https://developer.android.com/reference/android/database/sqlite/package-summary.html)，只是功能很陽春而已。

請如下圖來配置畫面，一共用到 2個`Button`，一個 `ListPicker`(讀取資料)，3個 `TextBox` 以及一個 `Label`。當然啦，還有最重要的 `TinyDB`。

按下[顯示標籤]按鈕時，會把所有的 tag 顯示出來，格式為 list。下圖中代表現在一共有 1~5 五個 tag。

![](/images/de508481af445ce9.png)

![](/images/3d4fe7bc683c4226.png)

按下[寫入資料]按鈕時，會把三個 `TextBox` 的內容組合成一個 list 後寫入資料庫，並在 Label 上顯示寫入成功的訊息。如下圖

為了方便使用者選取(您很有可能忘記是哪一個 tag)。我們在此把 tag 設定為 Listpicker 的元素，這樣就能透過 `ListPicker` 來選取它。是不是更方便了呢？

![](/images/1f2a23a2c8755314.png)

![](/images/3a1808cda858d749.png)

請在此點選您所要的 tag

![](/images/f05a633060fe5794.png)

![](/images/aaba16def4b2220f.png)

順利讀取資料！

![](/images/a4aaebec9288376e.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1N96IVgPLeQsEcGqYavnr0-X0Jw7Klhoq)
:::
