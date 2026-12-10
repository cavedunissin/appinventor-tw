---
title: "上傳照片到微軟認知服務Computer Vision API，使用 Makeblock CamVision"
---

# 上傳照片到微軟認知服務Computer Vision API，使用 Makeblock CamVision

本範例可將所拍攝的照片上傳到微軟認知服務Computer Vision API，經辨識之後可取得以下資料 ([English version please click me](/ai-vision/photo-analysis-with-microsoft-congitve-services-using-makebloc-ef0343))：

- 照片說明(a cat laying on a bed)
- 前景主色(灰色)
- 背景主色(灰色)
- 相片標籤(indoor, cat, wall, laying)

使用 [Makeblock 所開發的 CamVision extension 檔](https://learn.makeblock.com/en/user-makeblock-computer-vision-extension-for-app-inventor/)，另外也有控制其 `mBot` 機器人平台的 extension，我們也在測試中喔

注意：

1. 點選 Prepare 按鍵時，會把相機開起來(這時並沒有跳到拍攝預覽畫面，但的確已經開啟)，因此其他會用到相機的程式，例如條碼掃描程式(下載 apk 用) 會無法使用。請先關閉本程式再使用其他相機程式。

使用的照片：

### 程式說明

請先匯入 [Makeblock 的 CamVision aix檔](http://appinventor.makeblock.com/com.makeblock.appinventor.CamVision.aix)(建議另外存檔起來以免哪一天不見了)

#### 延伸閱讀：[如何匯入 .aix 擴充元件到 App Inventor 測試伺服器](https://www.appinventor.tw/import_aix)

#### Designer 頁面

1. `Button_Prepare`：開啟照相機、設定API Key
1. `Button_Photo`：照相
1. `Label`：顯示 Microsoft Computer Vision API 辨識結果 - 相片描述、前景主色、背景主色
1. `ListView`：顯示 Microsoft Computer Vision API 辨識結果 - 標籤
1. CamVision：負責上傳照片到 Microsoft Computer Vision API 並取得回傳結果。

辨識結果如下圖：

- 照片說明(a cat laying on a bed)
- 前景主色(灰色)
- 背景主色(灰色)
- 相片標籤(indoor, cat, wall, laying)

#### Blocks 頁面

Step1：

宣告變數。點選 `Button_Prepare`之後會打開照相機(此時其他會用到相機的程式已不可用)，設定 API Key，如果順利打開照相機的話，會在 Screen Title 上顯示 true 字樣。

接著再點選 `Button_Photo`，這時會拍攝一張照片 (本範例沒有將照片顯示在畫面中)。如果順利拍攝照片話，會在 Screen Title 上顯示 true 字樣。

STEP2：

照相完成之後，會自動呼叫 `CamVision.AfterPictureTaken`事件，將照片上傳到雲端。

接著會呼叫 `CamVision.AfterComputerVisionResult`事件，將相關結果都顯示出來。在此我們想知道的資訊有：辨識結果(DescriptionFromCV)、前景主色(ForegroundColorNameFromCV)、背景主色(BackgroundColorNameFromCV)與標籤(TagsFromCV)。

請注意如果API錯誤的話，將無法取得結果。

#### 申請微軟認知服務 API 金鑰

請用您的微軟帳號(@msn.com，哇哈哈我的還可以用，@hotmail.com) 登入[微軟認知服務](https://www.microsoft.com/cognitive-services/)。請點選 APIs -&gt; Computer Vision ，最後點選 Getting Started for free。

請勾選 Computer Vision，可以看到免費方案的限制為每個月5,000次呼叫，每分鐘20次(應該夠用)

申請成功之後，可以看到在 Computer Vision 下有兩把金鑰，請點選 Show 之後將該金鑰內容複製到 App Inventor 程式中。

您也可點選 Show Quota 看一下已用掉幾次呼叫

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1-h7MF-VviO9mNlz2xCxU5Evgk12PR1TM)
:::
