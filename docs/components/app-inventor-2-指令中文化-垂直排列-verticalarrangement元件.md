---
title: "App Inventor 2 指令中文化 垂直排列 VerticalArrangement元件"
---

# App Inventor 2 指令中文化 垂直排列 VerticalArrangement元件

Vertical-Arrangement 垂直排列

VerticalArrangement 元件可將多個元件從上到下排列，並對齊左邊。本元件只用來

排版，請將您想要縱向排列的元件放入其中即可。第一個子元件將位於最上方，第

二、第三就依序往下垂直排列。如果您想要將元件左右排再一起，請使用`HorizontalArrangement`。在 VerticalArrangement 中的所有元件都是垂直排列並對齊

左邊。有關 VerticalArrangement 的尺寸設定，請看以下說明：

1. 如果 VerticalArrangement 的 `Width` 屬性為 Automatic，則其實際寬度將由其下最

寬的元件來決定，但該最寬元件的 `Width` 屬性不可為 Fill Parent。

2. 如果 VerticalArrangement 的 `Width` 屬性為 Automatic，且其下的元件 `Width` 屬性

皆為Fill Parent，則其實際寬度將以所包含元件的寬度來自動決定。

3. 如果 VerticalArrangement 的 `Width` 屬性為 Automatic 且未包含任何元件，則其高

度為100 像素，則寬度將為 100。

4. 如果 VerticalArrangement 的 `Height` 屬性為 Automatic，則其實際高度將由所有元

件總高度來決定。

5. 如果 VerticalArrangement 的 `Height` 屬性為 Automatic，則所包含元件的 `Height` 屬

性則便設為 Fill Parent，但還是會當作 Automatic 來處理。

6. 如果 VerticalArrangement 的 `Height` 屬性為 Fill Parent 或指定像素，則所包含元件

的`Height` 屬性將被自動設為 Fill Parent，並平均排列不會重疊。

屬性

Visible

本項需設為真，才能在螢幕上看到本元件。

`VerticalArrangement.Visible` ：取得 VerticalArrangement 現在是否可被看見(boolean)

Set `VerticalArrangement.Visible`：設定 VerticalArrangement 為可/不可被看見

Width

元件寬度（ x 軸像素）。

`VerticalArrangement.Width` : 取得 VerticalArrangement 現在寬度(integer)

Set `VerticalArrangement.Width` : 設定 VerticalArrangement 寬度

![](/images/e11c697560f3bb47.png)

AlignHorizontal

水平對齊。數字1代表靠左對齊，數字2代表靠中間對齊，數字3代表靠右對齊

`VerticalArrangement.Height` : 取得 VerticalArrangement 現在的水平對齊方式(integer)

Set `VerticalArrangement.Height` : 設定 VerticalArrangement 的水平對齊方式

![](/images/f7b63998f1c8f23a.png)

AlignVertical

垂直對齊。數字1代表靠上對齊，數字2代表靠中間對齊，數字3代表靠下對齊

`VerticalArrangement.Height` : 取得 VerticalArrangement 現在的垂直對齊方式(integer)

Set `VerticalArrangement.Height` : 設定 VerticalArrangement 的垂直對齊方式

![](/images/63cb3c6b6510169c.png)

![](/images/d9803c538380e70c.png)

Height

元件高度（y 軸像素）。

`VerticalArrangement.Height` : 取得 VerticalArrangement 現在高度(integer)

Set `VerticalArrangement.Height` : 設定 VerticalArrangement 高度

![](/images/81a550ecd9115f52.png)
