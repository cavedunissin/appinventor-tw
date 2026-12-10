---
title: "App Inventor 2 指令中文化 PhoneNumberPicker 電話號碼選取器"
---

# App Inventor 2 指令中文化 PhoneNumberPicker 電話號碼選取器

PhoneNumber-Picker 電話號碼選取器

`PhoneNumberPicker`元件可讓使用者從Android裝置通訊錄中選擇某個聯絡人的電話號碼。

當使用者點選 `PhoneNumberPicker` 元件時，螢幕會跳到 Android 裝置通訊錄。點選完畢之後，下列屬性就會根據所選擇的聯絡人自動完成： 

- ContactName：聯絡人姓名。

- PhoneNumber：所選聯絡人的電話號碼。

- EmailAddress：所選聯絡人的主要電子郵件信箱。

- `Picture`：聯絡人大頭照，這可以當作 Image 或 ImageSprte 元件的 `Picture` 屬性。

其他屬性，包括文字對齊和背景顏色皆會影響 `PhoneNumberPicker` 元件的外觀，我們也可設定其是否可以被點選（`Enabled`） 。

屬性

EmailAddressList

聯絡人的電子郵件地址列表。

`PhoneNumberPicker.EmailAddressList` : 取得聯絡人的電子郵件地址列表。

FontTypeface

設定文字字形。

Text

設定顯示文字。

`PhoneNumberPicker.Text` ：取得 `PhoneNumberPicker` 的文字內容。

Set `PhoneNumberPicker.Text` ：設定 `PhoneNumberPicker` 的文字內容。

![](/images/565974ac1066fe99.png)

TextAlignment

設定文字對齊方式（左、中、右）。

TextColor

設定文字顏色。

Set `PhoneNumberPicker.TextColor`  ：設定 `PhoneNumberPicker` 的文字顏色。

`PhoneNumberPicker.TextColor` ：取得 `PhoneNumberPicker` 現在的文字顏色。

![](/images/e56d37f3baf40bbe.png)

![](/images/5f1e8820eb7f1d7b.png)

PhoneNumberList

聯絡人的電話號碼列表。

`PhoneNumberPicker.PhoneNumberList` : 取得聯絡人的電話號碼列表。

Visible

本項需設為真，才能在螢幕上看到本元件。

`PhoneNumberPicker.Visible` ：取得 `PhoneNumberPicker` 現在是否可被看見(boolean)

Set `PhoneNumberPicker.Visible`：設定 `PhoneNumberPicker` 為可/不可被看見

![](/images/ba3e8ddda815b8c6.png)

![](/images/a7e101fff7e58380.png)

ShowFeedback

於背景設定一個視覺化的按鈕。

Height

元件高度（y 軸像素） 。

`PhoneNumberPicker.Height`：取得 `PhoneNumberPicker` 現在高度(integer)

Set `PhoneNumberPicker.Height`：設定 `PhoneNumberPicker` 高度

![](/images/2469cf6fbb1f144d.png)

Enabled

本項需設定為真，才可使用本元件。

`PhoneNumberPicker.Enabled`：取得 `PhoneNumberPicker` 現在是否可使用(boolean)

Set `PhoneNumberPicker.Enabled`：設定 `PhoneNumberPicker` 為可/不可使用

![](/images/68617d4211282039.png)

![](/images/cadc0300ee12675f.png)

Width

元件寬度（x 軸像素）。

`PhoneNumberPicker.Width`：取得 `PhoneNumberPicker` 現在寬度(integer)

Set `PhoneNumberPicker.Width`：設定 `PhoneNumberPicker` 寬度

Image

設定顯示圖片。

`PhoneNumberPicker.Image`：取得 `PhoneNumberPicker` 的底圖。

Set `PhoneNumberPicker.Image`：設定 `PhoneNumberPicker` 的底圖。

![](/images/e4db684950e73267.png)

![](/images/829dccceb44de2c9.png)

方法

Open

`PhoneNumberPicker.Open` : 開啟 `PhoneNumberPicker`，效果同使用者親自點選一樣。

BrackgroundColor

設定背景顏色。

`PhoneNumberPicker.BackgroundColor` : 取得 `PhoneNumberPicker` 背景顏色

Set `PhoneNumberPicker.BackgroundColor` : 設定 `PhoneNumberPicker` 背景顏色

![](/images/24e8031b8630b454.png)

![](/images/bda7fff9ab25b022.png)

事件

`AfterPicking`()

when `PhoneNumberPicker.AfterPicking` : 使用者點選 `PhoneNumberPicker` 中某項目完成後呼叫本事件。

ContactName 

選擇聯絡人姓名。

`PhoneNumberPicker.ContactName` : 取得聯絡人名稱。

![](/images/fe2b98b966194049.png)

![](/images/3ece1fc04eb26deb.png)

`BeforePicking`()

when `PhoneNumberPicker.AfterPicking` : 使用者點選 `PhoneNumberPicker`，但還沒點選某項目時呼叫本事件。

EmailAddress

選擇聯絡人電子郵件地址。

`PhoneNumberPicker.EmailAddress` : 取得聯絡人的電子郵件地址。

![](/images/bb5896dc48b22dcb.png)

`GotFocus`()

when `PhoneNumberPicker.GotFocus` : 當指頭移到 `PhoneNumberPicker` 之上，代表現在可以點選本元件時呼叫本事件。

![](/images/bd60806677041d72.png)

![](/images/4dfbd7abc21b258a.png)

PhoneNumber

選擇聯絡人的手機號碼。

`PhoneNumberPicker.PhoneNumber` : 取得聯絡人的手機號碼。

`LostFocus`()

when `PhoneNumberPicker.GotFocus` : 當指頭移出 `PhoneNumberPicker`，代表不能點選本元件時呼叫本事件。

![](/images/73f756b299f42542.png)

![](/images/a267fa3816a0bb8f.png)

Picture

選擇聯絡人的照片。

`PhoneNumberPicker.Picture` : 取得聯絡人的圖片。

`TouchDown`(number x, number y)

When `PhoneNumberPicker.TouchDown` : 當使用者點擊 `PhoneNumberPicker` 時，手指放置在 `PhoneNumberPicker` 上，並讓手指留在那裏，回傳（x,y）座標代表使用者所點擊的位置。

![](/images/24ecbe25de44f8d3.png)

FontBold

設定文字粗體。

![](/images/80b4d47da83e7ce6.png)

![](/images/70810b601ba5e106.png)

`TouchUp`(number x, number y)

When `PhoneNumberPicker.Up` : 當使用者點擊 `PhoneNumberPicker`，手指離開 `PhoneNumberPicker` 時回傳（x,y）座標代表使用者手指離開的位置。

FontItalic

設定文字斜體。

![](/images/23d97864deda6fd0.png)

![](/images/e878e72b9f538abe.png)

FontSize

設定文字大小。

![](/images/d12045af7bd8f520.png)
