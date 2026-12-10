---
title: "App Inventor 2 指令中文化  Spinner 下拉式選單"
---

# App Inventor 2 指令中文化  Spinner 下拉式選單

Spinner下拉式選單

`Spinner` 元件會以一個快顯示窗來顯示清單元素。這些元素可在 Designer 或 Blocks 頁面中設定都可以，是透過將 `ElementsFromString` 屬性欄位設定為一個由逗號隔開的字串(例如：aaa, bbb, ccc 這樣的格式) ；或是在 Blocks 頁面去指定 `Elements` 。

屬性

Elements

設定文字元素來建立清單。

SelectionIndex

使用者所選擇項目的索引號碼，由1開始。如果未選擇任何項目，則本值為 0 。

![](/images/770a83b5bc2fc5e6.png)

Visible

設定本元件在螢幕上是否可視。True 為可視，False為隱藏本元件。

![](/images/23d39faec4088b81.png)

![](/images/1d21609baca0bbd0.png)

ElementsFromString

建立由一系列被逗號隔開的文字元素所組成的清單。

Width

元件寬度 （x軸像素）。

![](/images/bb5ebbfaa1e41b28.png)

![](/images/a3dcf0223bdae968.png)

Height

元件高度（y軸像素）。 

事件

AfterSelecting(text selection)

當使用者從下拉清單中選擇某個項目之後，自動呼叫本事件。

![](/images/70f90c2cc142ae76.png)

Prompt

設定跳出視窗的 Title 文字內容。

![](/images/d21ce07b2b828889.png)

![](/images/78c50641af12976b.png)

方法

DisplayDropdown()

顯示下拉式選單以供使用者選擇，這和使用者手動點選 spinner 的動作是一樣的。

Selection

回傳spinner被點選的項目。

![](/images/a1fe6fdc5a8c6ac4.png)

![](/images/31f85132ff37ff6c.png)
