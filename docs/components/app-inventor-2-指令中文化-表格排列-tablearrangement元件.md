---
title: "App Inventor 2 指令中文化 表格排列 TableArrangement元件"
---

# App Inventor 2 指令中文化 表格排列 TableArrangement元件

`TableArrangement` 表格排列

`TableArrangement` 元件可將多個元件以表格方式排列。本元件只用來排版，請將

您想要以表格排列的元件放入其中即可。包含於 `TableArrangement` 中的所有元件

將被放在不同行與列的格子中，每個格子只有一個元件能被看見。如果多個元件

放在同一個格子中，則只有最後被放進去的元件才能被看到。每一行中的元件皆

彼此垂直對準中心。在該列中最寬的元件確定列的寬度。當計算列的寬度時，Wid

th 屬性為 Fill Parent 的元件將由系統自動分配其寬度。但請注意，每一個元件都會

自動填滿該行寬度。在該行中最高的元件確定列的高度，但這些元件的 `Height` 屬

性不可為 Fill Parent。如果該列所包含元件的 `Height` 屬性皆為 Fill Parent，則該列

的實際高度將以所包含元件的高度來自動決定。

屬性

Visible

本項需設為真，才能在螢幕上看到本元件。

`TableArrangement.Visible` ：取得 `TableArrangement` 現在是否可被看見(boolean)

Set `TableArrangement.Visible`：設定 `TableArrangement` 為可/不可被看見

Height

元件高度（y 軸像素）。

`TableArrangement.Height` : 取得 `TableArrangement` 現在高度(integer)

Set `TableArrangement.Height` : 設定 `TableArrangement` 高度

![](/images/daf8bd038890d90c.png)

Width

元件寬度（ x 軸像素）。

`TableArrangement.Width` : 取得 `TableArrangement` 現在寬度(integer)

Set `TableArrangement.Width` : 設定 `TableArrangement` 寬度

![](/images/159da653275c7f98.png)

![](/images/339c53fb41c1d83a.png)
