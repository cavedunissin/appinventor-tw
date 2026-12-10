---
title: "簡易計步器結合tinyDB資料庫紀錄"
---

# 簡易計步器結合`tinyDB`資料庫紀錄

Designer頁面

請按照下圖來新增所需的元件, 點圖可看大圖. 頁面底端可下載本範例原始碼。

![](/images/1665778590f17f10.png)

Blocks程式設計

如果今日已開始計步，讀取今日步數，並將先前資料放至`ListPicker`。

![](/images/6561d66dedf4799c.png)

程序`readStep`為讀取微資料庫，取得今日步數。

![](/images/27284830031d1ffd.png)

按下`Button1`開始計步，Button暫停計步。

![](/images/c9dd21b197b69709.png)

![](/images/ed9ab33305383842.png)

若開始計步，顯示當前步數。

![](/images/f002c5a5c9ddcf41.png)

定時儲存步數至微資料庫，並更新當前步數。

![](/images/935ed07439115071.png)

於`Listpicker1`選擇日期後，讀取微資料庫，顯示當日步數，並換算成大卡數顯示。

![](/images/9b0ce9c276021572.png)

執行畫面

![](/images/720ee02bdb4bc77d.png)

![](/images/3982bb8f6d705a87.png)

![](/images/0024bfd8a9388331.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1yU4JIBFe_C6yxuPVKMM9Jxs5sAj9AMEb)
:::
