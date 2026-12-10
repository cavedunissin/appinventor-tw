---
title: "App Inventor 2 指令中文化 密碼輸入 PasswordTextBox元件"
---

# App Inventor 2 指令中文化 密碼輸入 PasswordTextBox元件

`PasswordTextBox`

component `PasswordTextBox1`

當使用者在`PasswordTextBox`元件中輸入密碼時，所有的輸入都會隱藏起來。

`PasswordTextBox`元件可說與`TextBox`元件完全一樣，只是會自動隱藏使用者的輸入內容。

我們可以藉由`PasswordTextBox`元件的`Text`屬性來存取其內容。如果`Text`屬性為空白，您可以使用Hint屬性來建議使用者應該輸入的內容。Hint屬性會以顏色較淡的文字顯示在`PasswordTextBox`元件中。

`PasswordTextBox`元件通常和按鈕元件搭配使用，使用者輸入密碼之後按下按鈕以執行後續動作。

屬性

BackgroundColor

設定背景顏色。

`PasswordTextBox1.BackgroundColor` : 取得 `PasswordTextBox` 背景顏色

Set `PasswordTextBox1.BackgroundColor` : 設定 `PasswordTextBox` 背景顏色

TextAlignment 

設定文字對齊方式(左、中、右) 。 

TextColor 

設定文字顏色。 

Set `PasswordTextBox1.TextColor` ： 設定 `PasswordTextBox` 的文字顏色。

`PasswordTextBox1.TextColor` ： 取得 `PasswordTextBox` 現在的文字顏色。

![](/images/226b1b44a3c51731.png)

Text

設定顯示文字。 

`PasswordTextBox1.Text` ：取得 `PasswordTextBox` 的文字內容。

Set `PasswordTextBox1.Text` ：設定 `PasswordTextBox` 的文字內容。

![](/images/5da26390f95ff007.png)

![](/images/ea0bd21b700ae62a.png)

Hint 

密碼提示。

`PasswordTextBox1.Hint` ：取得 `PasswordTextBox` 提示的文字內容。

Set `PasswordTextBox1.Hint` ：設定 `PasswordTextBox` 提示的文字內容。

Enabled

本項需設定為真，才可使用本元件。

`PasswordTextBox1.Eabled` : 取得 `PasswordTextBox` 現在是否可使用(boolean)

Set `PasswordTextBox1.Eabled` : 設定 `PasswordTextBox` 為可/不可使用

![](/images/c92ae6bd9107e48e.png)

![](/images/d9347ac28fb496ba.png)

Visible 

本項需設為真，才能在螢幕上看到本元件。 

`PasswordTextBox1.Visible` ： 取得 `PasswordTextBox` 現在是否可被看見(boolean)

Set `PasswordTextBox1.Visible` ： 設定 `PasswordTextBox` 為可/不可被看見

FontBold

設定文字粗體。

FontItalic

設定文字斜體。

FontSize

設定文字大小。

FontTypeface

設定文字字形。

Height

元件高度（y軸像素）。 

`PasswordTextBox1.Height` : 取得 `PasswordTextBox` 現在高度(integer)

Set `PasswordTextBox1.Height` : 設定 `PasswordTextBox` 高度

![](/images/cdd37fec93da7e0d.png)

事件 

`GotFocus`() 

When `PasswordTextBox1.GotFocus` : 當指頭移到`PasswordTextBox`之上，代表現在可以點選本元件時呼叫本事件。

![](/images/97388fbaf30df037.png)

![](/images/51291e04a1fb84ef.png)

`LostFocus`() 

When `PasswordTextBox1.LostFocus` : 當指頭移出`PasswordTextBox`，代表不能點選本元件時呼叫本事件。

Width 

元件寬度 （x軸像素）。 

`PasswordTextBox1.Width` : 取得 `PasswordTextBox` 現在寬度(integer)

Set `PasswordTextBox1.Width` : 設定 `PasswordTextBox` 寬度

![](/images/1aee53db36fac5e4.png)

![](/images/39dee591d857d1fd.png)
