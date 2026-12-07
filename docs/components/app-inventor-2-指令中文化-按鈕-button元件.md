---
title: "App Inventor 2 指令中文化  按鈕 Button元件"
---

# App Inventor 2 指令中文化  按鈕 Button元件

Button 按鈕

按鈕元件可在程式中設定特定的觸碰動作。按鈕可知道使用者是否正在按它。您可自由調整按鈕的各種外觀屬性，或使用 Enabled 屬性決定按鈕是否可以被點擊。

屬性

BackgroundColor ­

Button1.BackgroundColor ：取得按鈕的背景顏色

Set Button1.BackgroundColor ：設定按鈕的背景顏色。

Image 

按鈕的底圖，可為除了動態 gif 之外的各種圖檔，建議 png 為佳。 

Button.Image：取得 Button  的 底圖。

Set Button.Image：設定 Button  的底圖。

!

!

Enabled

如果本項屬性設定為真，則按鈕可被點選，反之則無法點選。

Button1.Enabled：取得按鈕現在是否可點選(boolean)

Set Button1.Enabled：設定按鈕為可/不可點選

Text 

Button 元件表面的文字，單位為 text。 

Button.Text：取得 Button  的文字內容。

Set Button.Text：設定 Button  的文字內容。

!

!

FontBold

文字為粗體。

FontItalic

文字為斜體。

FontSize

文字字體大小。

FontTypeFace

按鈕文字的字體種類。

Height 

按鈕高度。 

Button1.Height：取得按鈕現在高度(integer)

Set Button1.Height：設定按鈕高度

Alignment 

設定對齊方式（左、中、右）。 

TextColor 

設定文字顏色。

Set Button.TextColor：設定 Button  的文字顏色。

Button.Text Color：取得 Button  現在的文字顏色。

!

事件 

Click() 

When Button.Click：當使用者點擊並放開按鈕時，執行 do 區塊中的指令。

!

!

GotFocus() 

當指頭移到按鈕之上，代表現在可以點選本按鈕時呼叫本事件。

Width 

按鈕寬度，單位為整數。 

Button.Width：取得按鈕現在寬度(integer)

Set Button.Width：設定按鈕寬度 

!

LostFocus() 

當指頭移出按鈕，代表不能點選本按鈕時呼叫本事件。

!

!
