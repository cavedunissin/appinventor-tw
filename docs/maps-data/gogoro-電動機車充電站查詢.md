---
title: "Gogoro 電動機車充電站查詢"
---

# Gogoro 電動機車充電站查詢

Gogoro 電動機車最近在路上的能見度愈來愈高了，想不想寫一個app來查詢各充電站的資料呢？

Gogoro 將所有充電站的站點資料以 json 格式提供在網路上([https://wapi.gogoro.com/tw/api/vm/list](https://wapi.gogoro.com/tw/api/vm/list))，這樣就能透過 `Web`元件的 `jsonTextDecode` 指令來拆成 list。後續就很好做啦

一個充電站結構長這樣：

- Id: 站點ID
- LocName：站點名稱
- `Latitude`：站點緯度
- `Longitude`：站點經度
- ZipCode：郵遞區號
- Address：地址
- District：行政區
- City：縣市
- AvailableTime：服務時間
- AvailableTimeByte

您可以用類似[ codebeautify](https://codebeautify.org/jsonviewer) 這類型的網站，可以把 json 格式整理地漂漂亮亮，這樣在找資料就更方便了

程式執行畫面如下，初始畫面：

![](/images/b6e674aef18538c2.png)

先選擇縣市，再選擇該縣市的行政區。就可以看到該行政區下的所有站點。

![](/images/3b9f531861c13fc2.png)

![](/images/0054e55d85d009f4.png)

![](/images/ca02690b5452a0dd.png)

本程式感謝台大機械 (也是 CAVEDU 講師團喔！) 施力維同學

以下是台北市中正區的所有站點。站點的地址、開放時間與經緯度座標也會列出來，這時候點選[開啟地圖] 就可以將該站點的經緯度座標透過 ActicityStarter 丟給 Google Map app 來定位。

![](/images/181b79d96523ecc0.png)

另一方面，也可以根據您所在地來計算出離您最近的充電站在哪邊喔！

文山區的[蘋果派站]

![](/images/5f39978c1fa001d0.png)

![](/images/09aa129ba1d5aabf.png)

![](/images/8b55390ebd832cd7.png)

![](/images/a9cb5eea58762fd3.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1uabBzpPZdhXWtwm8KOgfOHNhegssycM8)
:::
