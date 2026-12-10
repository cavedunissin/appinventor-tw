---
title: "linestring 線字串元件"
---

# linestring 線字串元件

LineString 元件可在Map元件上繪製一連串開口的連續線段。若要增加新頂點，請將線段中任何一點拖移離開線段；若要改變頂點位置，請拖移頂點；若要刪除頂點，請單擊該頂點。

#### Properties 屬性

Description 描述

設定或取得顯示在資訊視窗中的描述。當使用者點擊時，資訊視窗就會出現。

#### Events 事件

Click 點擊

當使用者點擊線字串時，此事件就會執行。

![](/images/aeeb49e50b772778.png)

![](/images/6d7d3c6b0bb165b9.png)

Drag 拖曳

當使用者拖曳線字串時，此事件就會執行。

![](/images/b8cbb40e124c7ab0.png)

### Draggable 拖曳

### 設定或讀取使用者是否可以通過長按將其拖動到新位置來拖動線串。 

![](/images/03ebe68618c2a854.png)

![](/images/249699e7b4907bbd.png)

LongClick 長按

當使用者長按在線字串上，但是並沒有觸發拖曳的動作，此事件就會運作。注意，如果「可否拖曳（Draggable）」屬性為否的話，「長按」事件將不會被觸發。

![](/images/a112c771f59ac9cb.png)

![](/images/368d0495ef46fe18.png)

### EnaleInfobox 使用資訊框

當使用者點擊時，啟用或停用資訊視窗的顯示。

StartDrag 開始拖曳

當線字串開始被拖曳，此事件就會執行(在任何拖曳事件之前)

![](/images/05167227ae8dbb65.png)

![](/images/f45075ee11e6e777.png)

![](/images/be4d44f85c4db1f2.png)

Points 多個定點

LineString中頂點的列表，為緯度和經度數對。

StopDrag 結束拖曳

當線字串結束拖曳，此事件就會執行.

![](/images/eef3cb306f4df636.png)

![](/images/66066e427b0b97e2.png)

PointsFromString 點字串

用於填充LineString的GeoJSON格式的字串。在畫面編排編輯LineString將更新此屬性。

![](/images/608c8a74f20dd3b1.png)

![](/images/208af8bc4dd43991.png)

#### Methods 方法

DistanceToFeature(component `mapFeature`, boolean centroids) 到功能的距離（地圖功能（元件）,重心（布林值） ）

計算線字串與被指定的地圖功能（`mapFeature`）之間的距離。若多個重心（centroids）為真，計算出來的結果會是兩項功能的重心之間的距離。否則，會根據兩項功能最接近的點進行計算。此外，當重心為否，這個方法會回傳0，如果線字串與地圖功能相交或包含。如果一項錯誤產生，此項方法將會回傳-1。

StrokeColor 畫線顏色

設定或取得線條顏色

![](/images/6dc2f5265da5da2c.png)

![](/images/c9331f097eb5c919.png)

![](/images/76fdc72a225ec03f.png)

StrokeWidth 線寬

設定或取得線條寬度

DistanceToPoint(number latitude, number longitude, boolean centroids)

到點的距離（緯度（數字）,經度（數字）,重心（布林值））

運算線字串與被給予的經緯度之間的距離。如果重心為真，距離的計算是從線字串的中心一直到被給予的點。否則，距離將會從線字串最靠近被給予的點的那一點開始計算。此外，如果重心為否，並且被給予的點在線字串之內，那麼這個方法將會回傳0。如果錯誤發生，將會回傳-1。

![](/images/e20c4dd7a40abc1d.png)

![](/images/696247e052350917.png)

Title 標題

設定或取得顯示在資訊視窗內的標題，使用者點擊地圖功能時，標題就會出現。

![](/images/8f84ba9142fa7454.png)

![](/images/dba6577596eb4121.png)

![](/images/b4cdecf5636cf956.png)

Type 種類

取得功能的類型。以線字串元件來說，類型將會一直是「線字串」。

HideInfobox 隱藏資訊欄位

如果線字串為可見的，隱藏其資訊欄位。否則，將不會有任何動作。

![](/images/a23c50f934ddc905.png)

Visible 可見姓

設定或取得是否元件在螢幕上為可見，如果元件為可見，數值為真；如果元件隱藏，數值為否。

![](/images/fa1c31383e18a86a.png)

![](/images/24668aef731aff38.png)

ShowInfobox 顯示資訊欄位

如果圓形為不可見的話，顯示其資訊欄位。否則，此項方法將沒有任何影響。即使「啟用資訊欄位（EnableInfobox）」屬性為否，此項方法仍可被用來顯示資訊欄位。

![](/images/dd6245d665fd168e.png)

![](/images/d7a4645f3515b8e9.png)
