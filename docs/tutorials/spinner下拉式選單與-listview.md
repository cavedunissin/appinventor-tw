---
title: "Spinner下拉式選單與 ListView"
---

# Spinner下拉式選單與 ListView

App Inventor 2 最近釋出許多新的介面元件，本篇要來介紹Spinner 下拉式選單與 `ListView`。請直接新增元件如下圖，本範例只是介紹基礎用法。

source code 請在本頁面下方下載

執行程式之後，點選Spinner 就可以看到其內容，請注意在此無法客製化`Spinner`內容。

![](/images/9c965eb1f65ed826.png)

![](/images/27b58ca40a1c84dd.png)

![](/images/3eb61123d85f8d9c.png)

Spinner 與 `ListView` 都需要用一個 List 作為其內容。您可以直接寫好或是在程式中動態加入都可以。

在此宣告一個名為 name 的 list，內容為四個字串。並在`Screen1.Initialize`事件時將 name 指定為Spinner 與 `ListView`的內容。

`ListView` 需要設定高度，不然會沒辦法看到所有的內容。不過別擔心，`ListView`是可以上下拉動的。

![](/images/2708d080e327fad4.png)

![](/images/b303286d8aeedf02.png)

Spinner 被點選之後，使用`Notifier` 來跳出一個小視窗來顯示所選擇的結果。

您也可以使用這樣的概念來啟動瀏覽器到指定網頁、換頁(這兩者要用到 `ActivityStarter`元件) 或是觸發某些動作都可以。

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1aX1UiPdauHmrLHZaVWDMRlxvxADzIhbF)
:::
