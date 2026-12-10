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

![](/images/f6f617682322397c.png)

![](/images/3cd2325713784791.png)

Visible

本項需設為真，才能在螢幕上看到本元件。

Day

使用 `DatePicker` 所選取的最後一次 Day 日期數。

![](/images/0beeb9950ae42253.png)

![](/images/a6dbaa27e691e969.png)

Width

元件寬度 （x軸像素）。

Enabled

本項需設定為真，才可使用本元件。

![](/images/a3398d05c512b690.png)

![](/images/a22fa070ddaa9f20.png)

Year

使用 `DatePicker` 所選取的最後一次`Year` 值。

FontBold

設定文字粗體。 

![](/images/4fa26e4f8aa1b2a5.png)

![](/images/689d8b7398e62bff.png)

事件

AfterDateSet()

當使用者在對話框中選定某個日期之後，呼叫本事件。

FontItalic

設定文字斜體。

![](/images/4b2005e97bc134c6.png)

![](/images/ef740ecfa485b804.png)

`GotFocus`()

當指頭移到 DataPicker 之上，代表現在可以點選本元件時呼叫本事件。

FontSize

設定文字大小。 

![](/images/d64d14b23263ca27.png)

![](/images/830f9592513fcd00.png)

`LostFocus`()

當指頭移出 DataPicker，代表不能點選本元件時呼叫本事件。

`FontTypeface`(只能在Designer頁面設定)

設定文字字形。

Height

元件高度（y軸像素）。 

![](/images/9e580f639aa3281c.png)

![](/images/6a9451a0aa2b2d68.png)

`TouchDown`()

When `DataPicker.TouchDown` : 當使用者點擊DataPicker時，手指放置在DataPicker上，並讓手指留在那裏，回傳（x,y）座標代表使用者所點擊的位置。

Image

設定圖片。

![](/images/dce3b9d1120822ea.png)

![](/images/2e95624501f8c0d7.png)

`TouchUp`()

When `DataPicker.Up` : 當使用者點擊DataPicker，手指離開DataPicker時回傳（x,y）座標代表使用者手指離開的位置。

Month

使用 `DatePicker` 所選取的最後一次 `Month` 月數。請注意 1 代表一月，2代表二月，...12 代表十二月。

![](/images/1eda318bbc39e21f.png)

![](/images/e9c845c809c5287d.png)

方法

LaunchPicker()

啟動 `DatePicker` 快顯視窗。

MonthInText

回傳使用 `DatePicker` 所選取的最後一次月份名稱，資料型態為文字。

![](/images/8cff7aff13907437.png)

![](/images/da644494616300aa.png)

Shape(只能在Designer頁面設定)

設定按鈕的形狀（默認，圓形，矩形，橢圓形）。如果有顯示圖片則形狀不會被顯示。

ShowFeedback

設定當按下按鈕時，是否會有視覺性回饋效果 (背景圖案)。

SetDateToDisplay(number year, number month, number day)

讓使用者設定當 DataPicker 畫面跳出來時，所要顯示的日期。month 欄位可輸入1-12，day 欄位則是 1-31。

![](/images/c96d0742360e5e18.png)

![](/images/dd1caf2d1c22035e.png)

Text

設定顯示文字。

![](/images/145c40bb080d73b0.png)
