---
title: "Canvas運用之兩點觸控畫方形"
---

# Canvas運用之兩點觸控畫方形

說明:點擊`Canvas` 兩處，自動畫出一個長方形

![](/images/e7e099fba50ef51d.png)

![](/images/0e22662a07ef5d6f.png)

![](/images/d7271e169b6737c0.png)

![](/images/3419bd06f478476e.jpg)

以下列舉一程式寫法:

1. 使用`Canvas`的功能，計算移動量，作為判斷是否發生拖曳事件 

2. 將螢幕清空 

3. 取得起始座標與當前座標，以兩點擴展出長方形的四個角，並將其連線

![](/images/cb97b259b895d12c.png)

![](/images/7bcd541bbd96cbd9.png)

利用canvas也可畫等腰三角形與圓形

三角形寫法:

![](/images/492965396a2f4fca.png)

![](/images/e714d82af15b0618.png)

![](/images/fdc740b1c6305e87.png)

![](/images/c24dd030980c65c9.png)

![](/images/9b9e48c530e6a9dd.png)

圓形寫法:(`r=sqrt`(|x1-x|2+|y1-y|2)；兩個變數設定皆須歸零重新作判斷

![](/images/6ded95957c4d5560.png)

延伸功能: 存取與顯示及橡皮擦

利用`Canvas.SaveAs`寫下資料夾與檔名存下，並把路徑記下即可顯示

![](/images/4d76175ab035b043.png)

![](/images/94b57fe134c5148e.png)

用`Canvas.Dragged`作橡皮擦拖曳的動作，並將設定與畫布同顏色即可作擦布的動作。

與Goolge map作結合

![](/images/3a7c79bf3eae56c6.png)

![](/images/fa2b2339b310139b.png)

![](/images/e847bf7d3ee4487b.png)

![](/images/b94a4f1f0d0de76e.png)

使用`LocationSensor`定位，並用`WebViewer`連到Goolge Map的網頁；右邊為用RGB設定畫筆顏色

![](/images/321b99f6698989c6.png)

上圖為設定顯示地圖為道路圖

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1nFdbuR5-DaJ58835WqPa2PNCnSsyBWtd)
:::
