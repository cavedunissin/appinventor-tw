---
title: "App Inventor 2 指令中文化 SpeechRecognizer 語音辨識器"
---

# App Inventor 2 指令中文化 SpeechRecognizer 語音辨識器

Speech-Recognizer

使用語音辨識器元件聽取使用者口語，並以Android的語音辨識功能，將語音資料轉換成文字。

屬性

Result 

`SpeechRecognizer.Result` : 辨識器產生的最後一段文字資料。

事件

AfterGetting(Text result) 

`SpeechRecognizer.AfterGetting` : 在辨識器產生文字資料之後發出訊號，這個參數代表產生的文字資料。

![](/images/4fb9ac96c6085548.png)

![](/images/0a119abbd56c97da.png)

方法

GetText()

`SpeechRecognizer.GetText` : 請使用者發言，並將語音資料轉換為文字資料。

當有結果可用時，會發出 `AfterGettingText`事件訊號。

BeforeGettingText()

`SpeechRecognizer.BeforeGettingText` : 在辨識器呼叫之前發出訊號。

![](/images/da195b7318395d1e.png)

![](/images/c94601a3eb991bf1.png)
