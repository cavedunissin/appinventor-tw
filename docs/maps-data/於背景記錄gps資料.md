---
title: "於背景記錄GPS資料"
---

# 於背景記錄GPS資料

本範例說明如何使用App Inventor最新的 service功能來記錄 GPS 資料於背景。手機待機時仍可執行

本文感謝豐原高中郭再興老師熱情支援~

注意事項: 這個Service 網站仍然在發展中，必須使用英文版，不然編譯會出現錯誤；

另外撰寫好的程式，必須自行轉成 *`.apk` 下載到手機端執行。

請登入 http://services.appinventor.mit.edu 

後建立一個新專案就可以開工了。

Designer

參考下圖加上畫面上的元件，其中必較特別的是放置不可視元件Sensors-&gt;ApplicationMessenger，命名為Screen_ApplicationMessenger；它的LocalMessagesToReceive屬性設定成MsgName，稍後會用到

(二) 撰寫 `Task1`程式

1. 按下`Start_Button`按鈕啟動`Task1`任務，`Task1`從`startValue`取得傳入參數，用來設定`Clock1.TimerInterval`屬性，同時也將`TimerEnabled`、`TimerAlwaysFires`都設定為True，開始定期啟動。

![](/images/ef2bcf93e8d03a38.png)

2. 每次`Clock1`啟動，就會將目前時間，連同"MsgName”標題一併打包起來，送給Screen程式

![](/images/b3210847dfd032b1.png)

![](/images/fed2ce5276be7f6d.png)

3. `Task1`區域完整程式如下

![](/images/0a38947698f0a54e.png)

新增一個task命名為`Task1`

程式撰寫完畢，編譯並下載程式，請點選Build-&gt;App(provide QR code for .apk)。再用手機掃描條碼，下載程式安裝完畢後，執行程式

畫面中按下 [1.Start] 按鈕啟動Service，每隔1秒鐘就會看到`Task1`傳回來的最新時間，

若按下 [2.Stop] 就會中止service

![](/images/2a66f084255e8813.png)

![](/images/65da4f7a2c057350.png)

放置不可視元件`Clock`、ApplicationMessenger，並且命名為`Task_ApplicationMessenger`

再將`Clock1`的屬性`TimerEnabled`設定為False

加上GPS資料

接著來試試看如何自動記錄GPS經緯度資料

請在`Task1`中加入一個 `LocationSensor`元件

程式碼加入如下圖紅框內程式，就是把時間加上`LocationSensor1`的緯度與經度資料，整理成字串，傳送給`Screen1`程式顯示

![](/images/0b9edc06322e4ad8.png)

![](/images/31b86954b570f70d.png)

Blocks

接下來撰寫程式，分兩部分進行 : (一) `Screen1`的程式 (二) `Task1`的程式

(一) 撰寫`Screen1`的程式

1. 宣告cnt全域變數

2. 按下`Start_Button`按鈕，就啟動`Task1`這個任務，並且把`Interval_TextBox1.Text`的參數傳給`Task1`。接著在`Label1`顯示訊息 "Service Start….”

![](/images/b28804764c316d45.png)

執行後畫面如下，有了經緯度資料了

![](/images/51a85a62e756986e.png)

![](/images/b394dd97c95fb886.png)

3. 按下`Stop_Button`，就停止`Task1`任務，同時在`Label1`顯示訊息 "Service Stop”

4. 稍後`Task1`會傳送訊息過來，所以當接收到訊息時，就把變數cnt遞增1單位，連同接收到的message組合成新字串後，顯示到`data_Label`

5. Screen區域完整的程式如下

![](/images/8893f22871836eb8.png)

![](/images/a9d851a586deb73c.png)

寫入手機的 txt 檔

接著要將這些GPS資料寫入手機上的txt檔，因此要用到`File`元件。

請新增一個`File`元件到`Task1`的 Desiner畫面中。

修改`Task1`內的`Clock1.Timer`事件，程式碼如下圖

1. 首先宣告一個ldata的字串區域變數，並將時間、緯度、經度、換行字元，整理成字串

2. 將ldata的訊息送出去給`Screen`的程式顯示在螢幕上

3. 然後再把ldata的訊息存到根目錄下的檔案內 `/gpsdata.txt`

![](/images/710fc3870cc994c5.png)

![](/images/7998f6a217c250bf.png)

`Task1`完整程式如下圖

![](/images/b083eb64bc12202b.png)

啟動程式後，按下 [1.Start] 按鈕啟動服務，過一會兒，再到根目錄下找到 `gpsdata.txt`，打開檔案看到內容如下圖。 如果不要操作時，記得要按下 [2.Stop] 按鈕，不然`Task1`可是會一直運作，GPS是相當耗電的。

![](/images/0d1f8adb80effdfd.png)
