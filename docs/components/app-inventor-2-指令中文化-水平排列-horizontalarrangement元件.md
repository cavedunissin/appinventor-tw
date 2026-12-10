---
title: "App Inventor 2 指令中文化 水平排列 HorizontalArrangement元件"
---

# App Inventor 2 指令中文化 水平排列 HorizontalArrangement元件

Horizontal-Arrangement 橫向排列

`HorizontalArrangement` 元件可將多個元件從左到右橫向排列。本元件只用來排版

，請將您想要橫向排列的元件放入其中即可。如果您希望某個元件排在另一個元

件上方，請改用 VerticalArrangement。在 `HorizontalArrangement` 中的元件是沿水

平方向排列，並垂直對準中心。有關 `HorizontalArrangement` 的尺寸設定，請看以

下說明：

1. 如果 `HorizontalArrangement` 的 `Height` 屬性為 Automatic，則其實際高度將由它

所包含元件中最高的那一個來決定，但該元件的 `Height` 屬性不可設為 Fill Parent。

2. 如果 `HorizontalArrangement` 的 `Height` 屬性為 Automatic，但則它所包含元件 H

eight 屬性為 Fill Parent，則其實際高度將以所包含元件的高度來自動決定。

3. 如果 `HorizontalArrangement` 的 `Height` 屬性為 Automatic 且未包含任何元件，則

其高度為 100 像素。

4. 如果 `HorizontalArrangement` 的 `Width` 屬性為 Automatic，則其實際寬度將由所

有元件的總寬度來決定。

5. 如果 `HorizontalArrangement` 的 `Width` 屬性為 Automatic，則所包含元件的 `Width`

屬性則便設為 Fill Parent，但還是會當作 Automatic 來處理。

6. 如果 `HorizontalArrangement` 的 `Width` 屬性為 Fill Parent 或指定像素，則所包含

元件的`Width` 屬性將被自動設為 Fill Parent，並平均排列不會重疊。

屬性

Visible

本項需設為真，才能在螢幕上看到本元件。

`HorizontalArrangement.Visible` ：取得 `HorizontalArrangement` 現在是否可被看見(boolean)

Set `HorizontalArrangement.Visible`：設定 `HorizontalArrangement` 為可/不可被看見

Width

元件寬度（ x 軸像素）。

`HorizontalArrangement.Width` : 取得 `HorizontalArrangement` 現在寬度(integer)

Set `HorizontalArrangement.Width` : 設定 `HorizontalArrangement` 寬度

![](/images/1e4964888fdf38a1.png)

AlignHorizontal

水平對齊。數字1代表靠左對齊，數字2代表靠中間對齊，數字3代表靠右對齊

`HorizontalArrangement.Height` : 取得 `HorizontalArrangement` 現在的水平對齊方式(integer)

Set `HorizontalArrangement.Height` : 設定 `HorizontalArrangement` 的水平對齊方式

![](/images/53cce23a9f58ad28.png)

AlignVertical

垂直對齊。數字1代表靠上對齊，數字2代表靠中間對齊，數字3代表靠下對齊

`HorizontalArrangement.Height` : 取得 `HorizontalArrangement` 現在的垂直對齊方式(integer)

Set `HorizontalArrangement.Height` : 設定 `HorizontalArrangement` 的垂直對齊方式

![](/images/b2f21cc6763c14d6.png)

![](/images/c44ee2c19072190a.png)

Height

元件高度（y 軸像素）。

`HorizontalArrangement.Height` : 取得 `HorizontalArrangement` 現在高度(integer)

Set `HorizontalArrangement.Height` : 設定 `HorizontalArrangement` 高度

![](/images/a141744481538d91.png)
