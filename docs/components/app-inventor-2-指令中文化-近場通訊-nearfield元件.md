---
title: "App Inventor 2 指令中文化 近場通訊 NearField元件"
---

# App Inventor 2 指令中文化 近場通訊 NearField元件

`NearField` 近場通訊

近場通訊為一非可視元件，提供近場通訊(Near Field Communication)功能。目前為止，本元件只提供文字標籤的讀寫功能，且您的裝置必須支援NFC才行。

要讀寫文字標籤時，本元件的 ReadMode 屬性需設定為 True 才能讀取，反之 False 則是寫入。

屬性

LastMessage ­ 

上一筆訊息。

ReadMode ­ 

設定為讀取模式。

TextToWrite ­ 

準備要寫入的文字。

WriteType ­ 

寫入模式

屬性

TagRead

代表是否偵測到新的標籤。目前為止只支援一般的文字標籤，如同在 manifest 中所註明。請參閱 `Compiler.java` 檔案。

TagWritten

標籤寫入完畢時，呼叫本事件並執行內容。

![](/images/cd0658f853aecc6c.png)
