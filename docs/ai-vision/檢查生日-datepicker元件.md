---
title: "檢查生日 - DatePicker元件"
---

# 檢查生日 - DatePicker元件

本範例使用 `DatePicker`元件來算出使用者的歲數，並判斷是否為雙子座。如果是的話就顯示對應的文字與圖片。

在AI2 尚未推出 `DatePicker` 元件之前，我們只能用 `ListPicker` 來硬幹成日期或時間選取器，這時候光是 List 內容設定就很麻煩...  現在有了 `DatePicker` 就方便多了。

本範例中您會用到：

1. `DatePicker` 元件，用來設定使用者出生年月日。

2. `TextBox` 元件，用來顯示結果。

3. `Image`元件，用來顯示星座圖案。

先來看看如何操作。點選 `DatePicker` [選擇出生年月日]，設定好之後，就會顯示結果。請注意本範例只有判斷是否為雙子座。其他星座請您自行新增囉，差別只在於日期而已。

![](/images/786c65d38d85e531.png)

![](/images/044b270e52727e54.png)

![](/images/908cbc3a09e337d4.png)

程式介紹：

按下 `DatePicker` 並設定日期之後，會呼叫 `DatePicker.AfterDateSet` 事件。我們在此檢查兩個條件是否有一個成立：

月數 = 5 且 日數 &gt;= 21

月數 = 6 且 日數 &lt;= 21

如果條件滿足，就設定 `TextBox.Text` 為 [您是雙子座，今年] + (2014 - 年數) + [歲] 這個字串。並設定 `Image` 圖案設定為 03.jpg (請自行選擇您喜歡的星座圖檔喔)

反之則顯示 [您不是雙子座喔]，並將 Image 圖案設為空白。

![](/images/eaae590a38b1c4a1.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1zCX59uLcjAf2i-ULABcEgHWB4KmRb7Aw)
:::
