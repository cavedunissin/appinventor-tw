---
title: "App Inventor 2 指令中文化 Timepicker 時間選取元件"
---

# App Inventor 2 指令中文化 Timepicker 時間選取元件

### TimePicker   時間選取

這是一個按鈕，點選之後會跳出可讓使用者選擇時間的快顯視窗。

#### 屬性

BackgroundColor

設定背景顏色。 

Shape(只能在Designer頁面設定)

設定按鈕的形狀（預設，圓形，矩形，橢圓形）。如果有顯示圖片，則無法顯示形狀。

ShowFeedback

設定當按下按鈕時，是否會有視覺性回饋效果 (背景圖案)。

!

!

Text

設定顯示文字。

Enabled

本項需設定為真，才可使用本元件。

!

!

TextAlignment(只能在Designer頁面設定)

文字對齊方式(左、中、右) 。

TextColor

設定文字顏色。

FontBold(只能在Designer頁面設定)

設定文字粗體。 

!

!

Visible

本項需設為真，才能在螢幕上看到本元件。

FontItalic(只能在Designer頁面設定)

設定文字斜體。

!

!

Width

元件寬度 （x軸像素）。

FontSize(只能在Designer頁面設定)

設定文字大小。 

!

!

事件

AfterTimeSet()

當使用者在對話框中選定某個時間之後，呼叫本事件。

FontTypeface(只能在Designer頁面設定)

設定文字字形。

Height

元件高度（y軸像素）。

!

!

GotFocus()

當指頭移到本元件之上，代表現在可以點選本元件時呼叫本事件。

Hour

使用者上次使用本元件所選定時間的小時值，格式為24時制。如果上次所設定的時間為11:53 pm，則回傳 23。

!

!

LostFocus()

當指頭移出本元件，代表不能點選本元件時呼叫本事件。

Image

設定本按鈕的圖片路徑。如果您同時指定了 Image 與 BackgroundColor 的話，那麼只會顯示 Image。

!

!

Minute

使用者上次使用本元件所選定時間的分鐘值。

!
