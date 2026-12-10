---
title: "App Inventor 2 指令中文化 TinyWebDB 網路微型資料庫"
---

# App Inventor 2 指令中文化 TinyWebDB 網路微型資料庫

`TinyWebDB` 網路微型資料庫

非可視元件，藉由網路服務通訊來儲存與提取資訊。

請參考http://www.appinventorbeta.com/learn/reference/other/tinywebdb.html

屬性

ServiceURL

伺服器的網址

`TinyWebDB.ServiceURL`：取得伺服器的網址。

Set `TinyWebDB.ServiceURL`：設定伺服器的網址。

WebServiceError(text message) 

when `TinyWebDB.WebServiceError` : 表示與網路伺服器通訊時信號發生錯誤。

![](/images/aeb96615af358cb2.png)

![](/images/66a6a78c5963754f.png)

方法

`GetValue`(text tag) 

`TinyWebDB.GetValue` : 要求網路伺服器取得指定標籤下的指定數值，如果該標籤下沒有儲存任何數值，則網路伺服器會自行決定要回傳什麼，此元件會接收任何回傳的資料。

![](/images/1618b4f0b4112f2b.png)

事件

GotValue(text `tagFromWebDB`, any `valueFromWebDB`) 

when `TinyWebDB.GotValue` : 表示 GotValue 伺服器的請求已達成。

`StoreValue`(text tag, any `valueToStore`) 

`TinyWebDB.StoreValue` : 要求網路伺服器儲存指定標籤下的指定數值。

![](/images/3633ecb8b19051a3.png)

![](/images/399c10e908272a55.png)

ValueStored()

when `TinyWebDB.ValueStored` : 表示 ValueStored 伺服器請求的事件已達成。

![](/images/8d01f5d9bb352508.png)
