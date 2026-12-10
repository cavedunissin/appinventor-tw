---
title: "App Inventor 2 指令中文化 ContactPicker 聯絡人選擇器"
---

# App Inventor 2 指令中文化 ContactPicker 聯絡人選擇器

`ContactPicker` 聯絡人選擇器

`ContactPicker` 元件可讓使用者選擇 Android 通訊錄的一筆資料。

`ContactPicker` 元件是一個用來顯示裝置上通訊錄的按鈕，並可讓使用者選擇特定內容。

當使用者點選之後，請參考下列屬性：

- ContactName ：聯絡人姓名。

- EmailAddress：聯絡人的主要電子郵件。

- `Picture`： 聯 絡 人 大 頭 照， 照 片 property value for the Image or Image Sprite component. 

尚有其他屬性可用來設定`ContactPicker`元件之外觀，包括文字對齊、背景圖片以及事件（是否可點選）。

屬性

EmailAddressList

聯絡人的電子郵件地址列表。

`ContactPicker.EmailAddressList` : 取得聯絡人的電子郵件地址列表。

FontTypeface

設定文字字形。

Text

設定文字顯示。

`ContactPicker.Text` ：取得 `ContactPicker` 的文字內容。

Set `ContactPicker.Text` ：設定 `ContactPicker` 的文字內容。

![](/images/57ffa7a6d181b55c.png)

TextAlignment 

設定對其方式（左、中、右）。

TextColor 

設定文字的顏色。

Set `ContactPicker.TextColor`  ：設定 `ContactPicker` 的文字顏色。

`ContactPicker.TextColor` ：取得 `ContactPicker` 現在的文字顏色。

![](/images/69cb598c9906458a.png)

![](/images/6f0b26c083090e27.png)

PhoneNumber

聯絡人的主要電話號碼(較新的Android版本)。

`ContactPicker.PhoneNumber` : 取得聯絡人的主要電話號碼。

Visible

本項需設為真，才能在螢幕上看到本元件。

`ContactPicker.Visible` ：取得 `ContactPicker` 現在是否可被看見(boolean)

Set `ContactPicker.Visible`：設定 `ContactPicker` 為可/不可被看見

![](/images/7418bfbc1e7fc4e1.png)

![](/images/80e46e8a15b5f6b7.png)

PhoneNumberList

聯絡人的電話號碼列表。

`ContactPicker.PhoneNumberList` : 取得聯絡人的電話號碼列表。

Width 

元件寬度（x 軸像素）。

`ContactPicker.Width`：取得 `ContactPicker` 現在寬度(integer)

Set `ContactPicker.Width`：設定 `ContactPicker` 寬度

![](/images/ef99901f2a174b7d.png)

ShowFeedback

於背景設定一個視覺化的按鈕。

![](/images/0d64a90ad5864dba.png)

![](/images/70674ce9b83ae300.png)

Height 

元件高度（y 軸像素）。

`ContactPicker.Height`：取得 `ContactPicker` 現在高度(integer)

Set `ContactPicker.Height`：設定 `ContactPicker` 高度

Enabled

設定是否可以使用。

`ContactPicker.Enabled`：取得 `ContactPicker` 現在是否可使用(boolean)

Set `ContactPicker.Enabled`：設定 `ContactPicker` 為可/不可使用

![](/images/01c0be88845a7df7.png)

![](/images/ef369b381462ff7a.png)

事件

`AfterPicking`()

when `ContactPicker.AfterPicking` : 使用者點選`ContactPicker`中某項目完成後呼叫本事件。代表使用者選取了某位聯絡人。

Image

設定圖片。

`ContactPicker.Image`：取得 `ContactPicker` 的底圖。

Set `ContactPicker.Image`：設定 `ContactPicker` 的底圖。

![](/images/b3267592fe9e0cae.png)

![](/images/0a105052fcdc3987.png)

`BeforePicking`()

when `ContactPicker.BeforePicking` : 使用者點選 `ContactPicker`，但還沒點選某項目時呼叫本事件。

BackgroundColor

設定背景顏色。

`ContactPicker.BackgroundColor` : 取得 `ContactPicker` 背景顏色

Set `ContactPicker.BackgroundColor` : 設定 `ContactPicker` 背景顏色

![](/images/d241441e50943016.png)

![](/images/fd46583cdc997662.png)

`GotFocus`()

when `ContactPicker.GotFocus` : 當指頭移到 `ContactPicker` 之上，代表現在可以點選本元件時呼叫本事件。

ContactName 

聯絡人名稱。

`ContactPicker.ContactName` : 取得聯絡人名稱。

![](/images/2805e1d52359caca.png)

![](/images/4f973cbedd3f8ee2.png)

`LostFocus`()

when `ContactPicker.LostFocus` : 當指頭移出 `ContactPicker`，代表不能點選本元件時呼叫本事件。

EmailAddress

聯絡人的電子郵件地址。

`ContactPicker.EmailAddress` : 取得聯絡人的電子郵件地址。

![](/images/7d034a7aad47dc87.png)

`TouchDown`(number x, number y)

When `ContactPicker.TouchDown` : 當使用者點擊 `ContactPicker` 時，手指放置在 `ContactPicker` 上，並讓手指留在那裏，回傳（x,y）座標代表使用者所點擊的位置。

Picture

聯絡人的圖片。

`ContactPicker.Picture` : 取得聯絡人的圖片。

![](/images/1d7931b0dbcdebfd.png)

![](/images/6ed1b68eb3044023.png)

`TouchUp`(number x, number y)

When `ContactPicker.Up` : 當使用者點擊 `ContactPicker`，手指離開 `ContactPicker` 時回傳（x,y）座標代表使用者手指離開的位置。

FontBold 

設定文字粗體。

![](/images/2960ea72a9e392b6.png)

![](/images/809431264b0d9d5d.png)

方法

Open()

`ContactPicker.Open` : 開啟 `ContactPicker`，效果同使用者親自點選一樣。

FontItalic

設定文字斜體。

![](/images/a675b085b15eb23f.png)

![](/images/52a8d35dbb57911e.png)

FontSize 

設定文字大小。

![](/images/b000543ef0fb1c2d.png)
