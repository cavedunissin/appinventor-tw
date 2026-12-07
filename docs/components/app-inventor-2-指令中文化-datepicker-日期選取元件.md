---
title: "App Inventor 2 指令中文化 Datepicker 日期選取元件"
---

# App Inventor 2 指令中文化 Datepicker 日期選取元件

### DatePicker 日期選取

這是一個按鈕，點選之後會跳出可讓使用者選擇日期的快顯視窗。

屬性

#### BackgroundColor

#### 設定背景顏色。

TextAlignment(只能在Designer頁面設定)

文字對齊方式(左、中、右) 。

TextColor

設定文字顏色。

!

!

Visible

本項需設為真，才能在螢幕上看到本元件。

Day

使用 DatePicker 所選取的最後一次 Day 日期數。

!

!

Width

元件寬度 （x軸像素）。

Enabled

本項需設定為真，才可使用本元件。

!

!

Year

使用 DatePicker 所選取的最後一次Year 值。

FontBold

設定文字粗體。 

!

!

事件

AfterDateSet()

當使用者在對話框中選定某個日期之後，呼叫本事件。

FontItalic

設定文字斜體。

!

!

GotFocus()

當指頭移到 DataPicker 之上，代表現在可以點選本元件時呼叫本事件。

FontSize

設定文字大小。 

!

!

LostFocus()

當指頭移出 DataPicker，代表不能點選本元件時呼叫本事件。

FontTypeface(只能在Designer頁面設定)

設定文字字形。

Height

元件高度（y軸像素）。 

!

!

TouchDown()

When DataPicker.TouchDown : 當使用者點擊DataPicker時，手指放置在DataPicker上，並讓手指留在那裏，回傳（x,y）座標代表使用者所點擊的位置。

Image

設定圖片。

!

!

TouchUp()

When DataPicker.Up : 當使用者點擊DataPicker，手指離開DataPicker時回傳（x,y）座標代表使用者手指離開的位置。

Month

使用 DatePicker 所選取的最後一次 Month 月數。請注意 1 代表一月，2代表二月，...12 代表十二月。

!

!

方法

LaunchPicker()

啟動 DatePicker 快顯視窗。

MonthInText

回傳使用 DatePicker 所選取的最後一次月份名稱，資料型態為文字。

!

!

Shape(只能在Designer頁面設定)

設定按鈕的形狀（默認，圓形，矩形，橢圓形）。如果有顯示圖片則形狀不會被顯示。

ShowFeedback

設定當按下按鈕時，是否會有視覺性回饋效果 (背景圖案)。

SetDateToDisplay(number year, number month, number day)

讓使用者設定當 DataPicker 畫面跳出來時，所要顯示的日期。month 欄位可輸入1-12，day 欄位則是 1-31。

!

!

Text

設定顯示文字。

!
