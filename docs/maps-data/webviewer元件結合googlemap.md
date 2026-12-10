---
title: "WebViewer元件結合GoogleMap"
---

# WebViewer元件結合GoogleMap

幾乎每一本Android教學書籍中都會介紹如何在App畫面中載入Google Map，偏偏這不是一件太簡單的事。App Inventor雖然沒有辦法載入正規的 MapView，但還是可以利用 `WebViewer`元件 載入靜態圖片來達到很好的效果。重點是很好學，只要熟悉超連結的參數就可以了，現在就一起來玩吧！

以下的語法都可以直接在網路瀏覽器中開啟

延伸閱讀(文章中都有App Inventor原始碼可以下載): 

[[App Inventor教學]掃描QRCode後開啓GoogleMap定位](https://www.appinventor.tw/barcode_gmap)

[[App Inventor教學] Location Sensor 取得經緯度座標後，送出給Google Map 來定位](https://www.appinventor.tw/share/whereami)

下圖語法:[ https://maps.google.com/maps?q=25.03091,121.50437+(Hello~)](https://maps.google.com/maps?q=25.03091,121.50437+%28Hello%7E%29)

將地圖在中正紀念堂(25.03091,121.50437)置中, 點擊小標籤之後就會顯示[Hello~]小視窗

![](/images/4a3bebe484147b04.jpg)

下圖語法:[ https://maps.google.com/maps/api/staticmap?center=25.03091,121.50437&amp;zoom=18&amp;size=640x640&amp;sensor=false&amp;maptype=roadmap&amp;markers=color:blue%7Clabel:C%7C25.03091,121.50437](https://maps.google.com/maps/api/staticmap?center=25.03091,121.50437&zoom=18&size=640x640&sensor=false&maptype=roadmap&markers=color:blue%7Clabel:C%7C25.03091,121.50437)    (請注意 Google Static Map 已需要 API key 才能一定次數以下免費呼叫，請自行申請API key 即可)，例如：

https://maps.googleapis.com/maps/api/staticmap?center=Brooklyn+Bridge,New+York,NY&amp;zoom=13&amp;size=600x300&amp;maptype=roadmap &amp;`markers=color`:blue%7Clabel:S%7C40.702147,-74.015794&amp;`markers=color`:green%7Clabel:G%7C40.711614,-74.012318 &amp;`markers=color`:red%7Clabel:C%7C40.718217,-73.998284 &amp;key=`YOUR_API_KEY`

這是一張靜態圖片, 分段說明如下

`center=25.03091`,121.50437 : 地圖在此處置中.

`zoom=18` : 縮放比, 1最小(整顆地球). 23最大 (但要看該地是否有這個縮放比的照片).

size=640x640 : 圖片尺寸

`sensor=false` : 不接受手機GPS晶片的資料

`maptype=roadmap` : 地圖型態為街道圖, 您可以改為 roadmap, satellite(衛星圖), hybrid(街道與衛星混合圖) 還有 terrain (地形圖).

`markers=color`:blue%7Clabel:C%7C25.03091,121.50437 : 在25.03091,121.50437處加入大頭針, 藍色, 標籤文字C.

![](/images/a6a0ff1578cef211.jpg)

在一張圖中放入兩個大頭針

[https://maps.googleapis.com/maps/api/staticmap?center=%2025.03091,121.50437&amp;zoom=18&amp;size=320x320&amp;maptype=roadmap&amp;sensor=false&amp;markers=color:blue|label:S|25.03091,121.50437&amp;markers=color:green|label:G|25.03100,121.50480](https://maps.googleapis.com/maps/api/staticmap?center=%2025.03091,121.50437&zoom=18&size=320x320&maptype=roadmap&sensor=false&markers=color:blue%7Clabel:S%7C25.03091,121.50437&markers=color:green%7Clabel:G%7C25.03100,121.50480)

&amp;markers=color:blue|label:S|25.03091,121.50437   --&gt;在25.03091,121.50437處放置一個藍色，標籤為S的大頭針。

![](/images/48467dd9551f0ddc.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1oxffUDlVKUFqn2y93HgxHxmmekjw5YON)
:::
