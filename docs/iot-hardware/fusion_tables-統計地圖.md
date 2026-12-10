---
title: "Fusion_Tables 統計地圖"
---

# Fusion_Tables 統計地圖

功能說明

運用[ Google Fusion Tables](https://support.google.com/fusiontables/answer/2571232) 來儲存資料(Date、Note)，並使用`WebViewer` 元件來顯示 Google Fusion Tables。Google Fusion Tables 讓您能以更簡易的方式建立各類 GIS 統計地圖。

畫面製作說明

`Label`（標籤）、`WebViewer`、`FusiontablesControl`、`TextBox`（文字輸入塊）、`Button`（按鈕）

![](/images/d572592ace746c6d.jpg)

程式說明

Step1 宣告變數。

`TABLE_URL`：Fusion Tables的公開網址

`TABLE_ID`：Fusion Tables的ID

`API_KEY`：Fusion Tables的API密鑰

![](/images/6234c5fdba0ef927.jpg)

建立Fusion Tables

進入[https://support.google.com/fusiontables/answer/2571232](https://support.google.com/fusiontables/answer/2571232)

![](/images/5f8463b8d615f331.jpg)

![](/images/3d0b4c95f87a97fd.jpg)

![](/images/8e399f30bdd53130.jpg)

![](/images/55762be2634508b2.jpg)

![](/images/57312d2e6c5425b2.jpg)

![](/images/dbb63f1bb26675ef.jpg)

此為Fusion Tables的公開網址

![](/images/0b5681a5cfdc1280.jpg)

![](/images/974488d1ce9c2360.jpg)

![](/images/2225ec1d22c89079.jpg)

![](/images/f360b55a16ada2bb.jpg)

[1p4...`Pf4`] 此為Fusion Tables的ID

取得Fusion Tables的API密鑰

進入[https://code.google.com/apis/console/](https://code.google.com/apis/console/)

![](/images/43d41200cfb4c3b2.jpg)

![](/images/f88b9438c7bbeca0.jpg)

![](/images/ab2d3f603955ed07.jpg)

Step2：程式初始化時，設定Fusiontables的ApiKey，並設定`WebViewer`一開始要開啟的網頁 `URL`。

![](/images/e2aba51a6fbe75c3.jpg)

Step3：呼叫 procedure副程式，將值傳送給Fusion Tables 伺服器。

![](/images/8cb3bf02c635fd54.jpg)

![](/images/28fd62a36fd99d13.jpg)

Step4：取得Fusion Tables 伺服器回傳的訊息並顯示在 `WebViewer`中。

![](/images/ecb3a38a43f6a345.jpg)

手機畫面

![](/images/9050519cc2e36d5c.png)

![](/images/41b406ff266ada7e.png)

![](/images/c8b0b4126386cd0b.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1E4YjLs4sCC9mN-83JqpB6MTSyKD3yUAY)
:::
