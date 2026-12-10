---
title: "將GPS座標透過 email 送出"
---

# 將GPS座標透過 email 送出

本範例示範如何使用 `ActivityStarter` 元件將當下的GPS座標值透過 email 寄送出去。在此使用按鈕或是手機晃動時都會自動切換到 Gmail 郵件軟體畫面。App Inventor 2 程式碼請於本頁面最下方下載。

請注意：

1. 在此的 email 是指 Gmail app 而非模擬器上的 email 軟體，因此本範例需使用實體手機才可執行。

2. Location Sensor 需實際安裝到手機上才可取得座標. 使用 Emulator 或是 AICompanion 都只能回傳 0。

3. 為了避免手機變成病毒郵件跳板，因此Android 預設只能自動切換到 Gmail 畫面，使用者需要親自按下發送才能寄送郵件。

畫面很簡潔，三個 `TextBox` 、一個按鈕、`ActivityStarter`用來啟動 Gmail、一個 `LocationSensor`、一個`AccelerometerSensor`。

以下為程式安裝於手機後的截圖：

程式主畫面

![](/images/3ec59031aeea6818.png)

![](/images/bef4e5d279b64f7e.png)

點選[寄信]按鈕之後會詢問您所要使用的郵件軟體，在此請選擇Gmail

宣告一個 email 副程式，用來組合相關參數後填入 `ActivityStarter.DatUri`。也就是 Gmail 所需的欄位：

mailto: --&gt;收件人

subject= --&gt;信件主題

body= --&gt;郵件內文

在此使用 `TextBox.Text`，或者您可自行寫成固定值。

![](/images/86effaeaebe19c1e.png)

可以看到相關的參數都填好了，快點發出求救信吧

![](/images/38341211c9bc3091.png)

![](/images/f7aab3cbfe500af1.png)

按下按鈕或是甩動手機都會呼叫這個副程式。

![](/images/dae71e44c27454f5.png)

![](/images/68f5bfc49815b7c7.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1au9tV6VKBOxAjAbShkVObhFpvxUShqWi)
:::
