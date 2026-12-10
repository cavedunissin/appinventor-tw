---
title: "學校附近哪裡有好吃的 - ActivityStarter 與 Google Static Map"
---

# 學校附近哪裡有好吃的 - ActivityStarter 與 Google Static Map

使用[ Google Static Map](https://developers.google.com/maps/documentation/staticmaps/?hl=zh-tw) 列出學校首頁以及附近有哪些好吃的餐廳，還可以開啟網頁與Facebook 粉絲專頁。

您可以以本範例為發想，加入更多方便的功能：例如打電話。

重要元件有 `ActivityStarter` （用來開啟網頁），並藉由多個 Screen 來管理程式。

本範例為台北城市科技大學游同學完成，感謝。

在主畫面中，一共有 . ~ F 共六個按鈕，分別代表台北城市科技大學，達文士義大利咖啡餐廳，藝大咖啡館，台北寶萊納餐廳，九龍快餐與八方雲集。

畫面首頁的 `Image` 元件使用了 Google Static Map 載入，畫面置中處即為台北城市科技大學，其餘各點就是餐廳。Google Static Map 教學請參考[[WebView結合GoogleMap](https://www.appinventor.tw/webviewer_googlemap)]。

以下是所有畫面：

![](/images/9e7d90a096aa71fc.png)

![](/images/e5afdf79b1118ff1.png)

![](/images/591cca2659ca91c5.png)

![](/images/ef7d96f3c41e38a4.png)

![](/images/19569fe1213e89cb.png)

本範例將學校首頁與各餐廳資訊都用獨立的 Screen 來管理，因此除了原本的 `Screen1` 之外，還有 ScreenA~ ScreenF 共7個`Screen`元件。點選主畫面中的按鈕(顏色圈圈)就可以跳轉到該頁面。在此使用 open another screen 指令。

![](/images/385e343a1117c9ec.png)

![](/images/d69cc3da91ed8fa8.png)

![](/images/e6ef0ceb976139ba.png)

八方雲集的官方網站與Facebook 粉絲頁

![](/images/1bdd902a84e940f8.png)

![](/images/36f1aca41da755d7.png)

![](/images/ac8c4cbb09e54e72.png)

以ScreenA (台北城市科技大學)為例，可再點選按鈕來開啟[網站](https://www.tpcu.edu.tw/bin/home.php)與[Facebook 粉絲頁](https://zh-tw.facebook.com/seetpcu)，都是使用 `ActivityStarter` 來做到。

![](/images/71715955d6aab0b1.png)

![](/images/861fa1920c291790.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1OCm7ioUqDwcM98cQBZAZG_tYxc86EFyl)
:::
