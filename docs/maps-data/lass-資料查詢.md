---
title: "LASS  資料查詢"
---

# LASS  資料查詢

[LASS（Location Aware Sensing System）](https://lass-net.org/)是一套開源和公益的「環境感測器網路系統」，是一群熱情的朋友針對空氣污染所建置的系統。由於空氣品質是小範圍的變化，例如校園內與十字路口可能只差50公尺，但空氣品質應該差很多吧！LASS就是讓有意願盡一份力的朋友，都能將感測器的資訊丟上LASS server，完全是 bottom-up 的概念，在一年多的時間之內就已經是相當知名的專案了。

LASS 針對許多物聯網開發板（Arduino、Raspberry Pi、LinkIt ONE、Realtek Ameba等等）都有現成的程式碼可以套用，裝置上線之後就能在[LASS空汙地圖](https://lass-net.org/air-pollution-map/) 看到各個測站的狀態。也可以購買[套件包](https://www.icshop.com.tw/advanced_search_result.php?keywords=LASS+Field+Try&x=0&y=0)喔！

[教學請點我](https://lass-net.org/tutorial/)

本文將說明如何使用 App Inventor 取得 LASS 各測站的資料，格式為JSON，網址為[http://nrl.iis.sinica.edu.tw/LASS/last-all-airbox.json](http://nrl.iis.sinica.edu.tw/LASS/last-all-airbox.json)

App功能很簡單，取得資料之後把 JSON 轉成陣列（list）放入 Listpicker，點選某個站之後會把該站的資料顯示在畫面上，並可將該測站開啟於手機的 Google Map （透過 App Inventor 的 `ActivityStarter` 把測站經緯度資料傳給 Google Map）

#### 操作

初始畫面如下，請點選[更新資料]按鈕，完成之後會在 `Screen.Title` 顯示OK，代表資料都爬回來了。

接著點選[選擇站點]就可以看到各個測站的內容。請注意App Inventor 會把JsonTextDecode結果按照字母排序，而非原本定義的順序。我覺得有點多餘啦，但總之它是這樣做了。

點一個喜歡的站吧！

{

"`gps_lat`": 25.04,

"`gps_num`": 9,

"`s_t0`": 24.75,

`SiteName`: "74DA3895C458",

`timestamp`: "2016-11-29T09:36:32Z",

"`gps_lon`": 121.614,

"`s_d0`": 40,

"`s_h0`": 73,

"`device_id`": "74DA3895C458"

}

緯度

GPS衛星數量

溫度

測站名稱（可自由設定）

時間戳記

精度

PM2.5濃度

濕度

裝置ID

![](/images/c62a4b31a64a211f.png)

#### Designer頁面

介面排版方式沒有特別規定，本app重點元件有

1. web：取得指定網頁內容，並將 JSON格式轉為陣列
1. `ActivityStarter`：將測站經緯度資料傳給手機上的 Google Map 來檢視該測站位置。並設定其屬性：

    1. `Action`: `android.intent.action.VIEW`
    1. `ActivityClass`: `com.google.android.maps.MapsActivity`
    1. `ActivityPackage`: `com.google.android.apps.maps`

以下是三組測站的執行結果，分別是在台中南屯、加拿大與台北市河堤國小。

測站名稱為自訂，所以不一定可由測站名稱看出所在地，但是透過Google Map定位就很方便囉

![](/images/da64c2dbc4832286.png)

![](/images/8b7daa8244fb4bca.png)

![](/images/d942b845e2c1ecf8.png)

#### Blocks頁面

1. 宣告一個 temp 用來儲存 JsonTextDecode 之後的陣列。按下按鈕去取得LASS JSON網頁內容。`Web`元件會在爬完網頁之後，呼叫 `Web.GotText`事件，在此我們將 `reponseContent`（就是網頁文字）轉為陣列之後存入 temp。完成之後會把 `Screen.Title` 設為OK，代表做完了。

您可使用這個網站來檢視 JSON資料，別忘了電腦不需要看排版。

[https://www.jsoneditoronline.org/?url=http%3A%2F%2Fnrl.iis.sinica.edu.tw%2FLASS%2Flast-all-airbox.json](https://www.jsoneditoronline.org/?url=http%3A%2F%2Fnrl.iis.sinica.edu.tw%2FLASS%2Flast-all-airbox.json)

![](/images/23bceecb51165f0c.png)

![](/images/1e1a2e5c0f6f2609.png)

![](/images/0f76ea42552e35c1.png)

2. 指定 `ListPicker`內容

點選 `ListPicker` 之前，把其元素（`Elements`）指定為temp陣列內容。由於尚未取得資料，所以在此先把 `Button_Map`設為無法點選，否則開啟Google Map 會有錯誤。

![](/images/ac7aa075289848b7.png)

3. 點選後取出相關資訊

這一段看起來很可怕，其實就是剝洋蔥而已。在此要顯示五筆資料：測站名稱、PM2.5、溫度、濕度與測站座標（經度+緯度）。以測站名稱（Sitename）來說，就是先取得 temp 這個陣列的所點選項目編號（`ListPicker.SelectionIndex`，點第一項就是1號）

接著再抽其1號元素（[Sitename, 台北市大直國小] 這個陣列） 的2號（台北市大直國小），這樣就好了，其他欄位的做法完全一樣只是編號不同而已。請參照下圖即可。

最後把 `Button_Map` 設為可點選，代表準備好把經緯度資料傳給 Google Map了。

![](/images/46840531e7d1b268.png)

![](/images/77a172642866971f.png)

相關資料

- [GOGORO 電動機車換電站查詢](https://www.appinventor.tw/gogorosa)
- [空氣品質即時汙染指標，包含PM10、PM2.5、CO、NO、NO2、O3等空汙指標](https://www.appinventor.tw/airpollution)

- [中央氣象局紫外線強度資料查詢](https://www.appinventor.tw/uv_alert)

![](/images/b9f8cac7c80eca08.png)

4. 開啟Google Map

按下[`Button_Map`] 就會將 `ActivityStarter` 的DataUri 設為 “geo:0,0?q=” + `Label_loc.Text`，就是把測站經緯度資料傳給 Google Map，這樣就可以把該測站的位置開啟於手機的 Google Map

![](/images/a5b2973185562a78.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1whCax8iIgaRyWA9qY3HDfq2HQ3Rz6fC4)
:::
