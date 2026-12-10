---
title: "Location Sensor 取得經緯度座標後，送出給Google Map 來定位"
---

# Location Sensor 取得經緯度座標後，送出給Google Map 來定位

畫面製作說明：

使用元件：

`Label`（標籤）、`HorizontalArrangement`（水平排列）、`Button`（按鈕）、`Notifier`（通知元件）、`ActivityStarter`(啟動活動)、`LocationSensor`(位置感應器)。

畫面配置：

1. 進入MIT App Inventor官方網站 --&gt; App Inventor2 --&gt; Start new project（新建一個專案）--&gt; Project name為「WhereAmI」或自行命名。

2. User Interface 元件區新增一個`Button`（按鈕），將元件名稱改為「`Button_location`」，在右側的Properties屬性欄中將Text欄位改為「按我定位」，FontSize欄位改為「30」，其餘不變，在依序新增以上所需的`Button`（按鈕）。

3. Layout元件區新增一個`HorizontalArrangement`（水平排列），將元件名稱為「`Button_location`」與「`Button_Gmap`」拖到`HorizontalArrangement1`元件內。

4. User Interface 元件區新增一個`Label`（標籤），將元件名稱改為「`Label_info`」，在右側的Properties屬性欄中將FontSize欄位改為「20」，其餘不變，在依序新增以上所需的`Label`（標籤）。

![](/images/44972e84a3c1f083.png)

5. User Interface 元件區新增一個`Notifier`（通知元件），Connectivity 元件區新增一個 `ActivityStarter`(啟動活動)，Sensors元件區新增一個`LocationSensor`(位置感應器)。

程式碼說明：

1. 點選`Blocks`開啟Blocks Editor視窗。

2. 進入Blocks Editor之後，依序新增以下指令，並組合如下圖

A. Built-In --&gt; Variables--&gt; initialize global name to指令 ，請將name 改為「loc」--&gt; to欄位為「(空白)」字串常數，表示宣告一個全域變數名稱為loc的空白字串常數，此變數可以讓任何指令存取。

B. Screen --&gt; Button_location --&gt; when Button_location.Click事件，代表當「按我定位」（Button_ location）按鈕被按下後，會執行所包含的所有動作。

C. Built-In --&gt; Variables --&gt; set global loc to指令 --&gt; to欄位為

         Built-In --&gt; Text --&gt; join指令，點選 join 裡面藍色的框框，將左邊的 string 再拉            三個去右邊，在 join 後面分別加上「geo:」字串、LocationSensor1.Latitude            屬性(Android裝置的緯度)、「，」字串、LocationSensor1.Longitude屬性                (Android裝置的經度)所組合而成的一個字串(Built-In --&gt; Text --&gt; join指令)，表            示將loc字串變數值改為以上所組合而成的字串。

D. Screen  --&gt; set Lable_location.Text to指令 --&gt; to欄位為loc字串變數

(Built-In --&gt; Variables --&gt; get指令)，表示將loc值顯示在Lable_location標籤上。

E. Screen --&gt; Button_Gmap --&gt; when Button_ Gmap.Click事件，代表當「前往地圖」（Button_ Gmap）按鈕被按下後，會執行所包含的所有動作。

F. Screen --&gt; Notifier1--&gt; call Notifier1.ShowChooseDialog指令，message欄位為「Launch Google Map?」，title欄位為「!!!」，button1Text欄位為「OK」， button2Text欄位為「NO」，意指當按下「前往地圖」（Button_ Gmap）按鈕時，會出現一個選擇框。

G. Screen --&gt; Notifier1--&gt; when Notifier1.AfterChoosing指令，意指如果選擇choice欄位的值，則執行所包含的所有動作。

H. Built-In --&gt; Control --&gt; if判斷式，判斷如果所選的值為ok，則用 ActivityStarter來呼叫Android裝置上的WebKit瀏覽器，網址是從DataUri來指定，為loc字串變數(Screen --&gt; set ActivityStarter1.DataUri to指令，to欄位為loc字串變數；My Blocks --&gt; call ActivityStarter1.StartActivity指令)，執行then所包含的所有動作。

I. Screen --&gt; Screen1 --&gt; when Screen1.Initialize事件，表示一啟動應用程式就會呼叫此事件所包含的所有動作，主要用來初始化某些變數及前置操作。

J. Screen --&gt; Label_info --&gt; set Label_info.Text to指令， to欄位為將LocationSensor1.ProviderName屬性(目前服務提供者名稱)、「，」字串，LocationSensor1.TimeInterval屬性組合成一個字串(Built-In --&gt; Text --&gt; join指令)，表示將Label_info標籤值改為以上所組合而成的字串。

K. Built-In --&gt; Variables --&gt; set global loc to指令 --&gt; to欄位為C.組合。

L. Screen --&gt; LocationSensor1 --&gt; when LocationSensor1.LocationChanged事件，改變GPS定位紀錄為C.組合。

![](/images/6ac5171d47ad7351.png)

![](/images/893443fd793a5337.png)

![](/images/56fc60838b370cc0.png)

![](/images/b273f779597553ff.png)

![](/images/1242818f7f30fda6.png)

手機模擬畫面展示：

1. 點選Blocks Editor右上方的 `New Emulator`來啟動模擬器。（如您使用實體Android裝置，本段可跳過）。

2. 點選Blocks Editor右上方的 `Connect to Device...` ，接著點選`Emulator 5554` 或您的裝置將程式安裝到指定裝置. 安裝時電話圖樣會變成黃色並閃動。

![](/images/fae8fe6f386e4d23.jpg)

![](/images/89d54c8e6421633e.jpg)

3. 請將模擬器解鎖（很容易忘記這一步）就可以看到程式了。

4. 啟動程式後直接取得經緯度座標並顯示，點選「前往地圖」按鈕後先跳出確認視窗。

![](/images/a83d5617122ea94c.png)

![](/images/3d96b8c945ddd7ee.png)

5. 順利啓動Google Map並定位到台北101。

![](/images/45f6add44e3c34e6.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1ZE4AXmyU2dRDGM-xL5LO1NZMGVqm5eEO)
:::
