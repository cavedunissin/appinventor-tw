---
title: "App Inventor 2 指令中文化  錄影機 Camcorder 元件"
---

# App Inventor 2 指令中文化  錄影機 Camcorder 元件

Camcorder 錄影機元件

A本元件會使用裝置上的錄影機來錄製影片。影片錄好之後，會以 `AfterRecording` 事件以參數回傳該影片的檔名。舉例來說，該檔名就可用來指定為 `VideoPlayer` 元件的影片來源 (`source`)。

事件

`AfterRecording`(text clip)

代表已使用相機錄製好一部影片，並回傳影片路徑。

方法

#### RecordVideo()

#### 錄製影片，完畢後呼叫 AfterRecoding 事件。

![](/images/fec0e3972af5cf32.png)

![](/images/d819ff532698b8f7.png)
