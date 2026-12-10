---
title: "TTS元件 - 說出我的名字"
---

# TTS元件 - 說出我的名字

TTS元件（`TextToSpeech`）可以讓手機說出指定的字串內容，還可以調整不同語系與國家，相當有趣！

在範例中使用了 Textbox 來輸入您要念出的名字，搭配兩個 `CheckBox` 來更改性別，最後按下「說話」按鈕後就可以聽到手機說話了（記得打開聲音）。

「選擇語言」是一個 `ListPicker`，點選之後可以選擇 eng, ita, fra, deu 等四種語系。分別代表英語，義大利語、法語與德語等。（詳細設定請參考 [TTS的語系與國家說明](https://appinventor.mit.edu/explore/content/other-components.html#TextToSpeech)）

![](/images/4c10a8a1b4d4f023.png)

程式的關鍵在於按下`Button_Speak` 之後，要 TTS元件說出「Hello, my name is （`TextBox` 輸入內容）I am a （gender 變數值）」。我們透過 `make` text 指令將多個字串組合在一起，這是很常用的技巧

![](/images/f0a186845140d821.png)

`CheckBox_boy` 與 `CheckBox_girl` 是用來改變 gender 的內容，當勾選其中一個時，會把另一個取消勾選（本範例暫不考慮雙性人吧...），並設定 gender 為 「boy」或「girl」。

![](/images/94796a9cff589d83.png)

Listpicker 點選之前先將其內容設定為 lan 清單內容，點選之後則將點選項目設定為 TTS元件的 Language，藉此改變ㄨ

![](/images/08f42d882032d093.png)

gender 是一個文字變數，lan 則是文字清單。

![](/images/662097a127e97068.png)

實際執行畫面與選擇語言清單

![](/images/277513e9d639ec50.png)

![](/images/c279b8f762fd43a4.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1PkSEz7FjgosyKTaAJue3Bptf1bYRbUvI)
:::
