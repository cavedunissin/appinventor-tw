---
title: "HelloAppInventor"
---

# HelloAppInventor

本程式原始碼附於本頁最下方.

難度: 0.5 (滿分10)

使用元件: `Button`(按鈕), `Label`(標籤).

1. 進入App Inventor官方網站 --&gt;  My Projects頁面, 建立一個名為HelloAppInventor的專案.

2. 由左側的Basic 元件區新增一個按鈕`Button`, 背景顏色設為綠色, 字體大小設為30, 文字設為"請按我", 寬度設為`Fill Parent`. 其餘不變.

![](/images/9fa8a69c983131c9.jpg)

(點選可檢視大圖)

3. 由左側的Basic 元件區新增一個標籤Label, 字體大小設為30, 文字設為"" (無內容, 因為要另外指定內容), 寬度設為`Fill Parent`. 其餘不變.

![](/images/f599b856cb67c24a.jpg)

(點選可檢視大圖)

4. 將`Screen1`的Title設為`Hello App Inventor`, 代表本程式名稱. 到本步驟頁面設計完成.

![](/images/55a061c14cc2b6c1.jpg)

(點選可檢視大圖)

5. 點選`Open the Blocks Editor`進入Blocks Editor, 會先下載一個`AppInventorForAndroidCodeblocks.jnlp`檔, 點選後即可開啟Java並進入Blocks Editor.

6. 進入Blocks Editor之後, 依序新增以下三個指令, 並組合如下圖.

    i. My Blocks --&gt; Button1 --&gt; when Button1.Click事件, 代表當Button1被按下時, 執行所包含的動作.

    ii. My Blocks --&gt; Label1 --&gt; set Label1.Text to 指令, 代表設定Label1的文字(Text)內容為本指令右方插槽中的參數. 

    iii. Built-in --&gt; Text --&gt; text參數, 將其內容"text" 改為 "Hello! App Inventor"

    本段指令代表: 按下`Button1`時, 將`Label1`的文字內容改為 "Hello! App Inventor".

![](/images/5a6edbe6b0ef23fe.jpg)

(點選可檢視大圖)

7. 點選Blocks Editor右上方的 `New Emulator`來啟動模擬器. (如您使用實體Android裝置, 本段可跳過).

8. 點選Blocks Editor右上方的 `Connect to Device...` , 接著點選`Emulator 5554` 或您的裝置將程式安裝到指定裝置. 安裝時電話圖樣會變成黃色並閃動.

![](/images/9cec1c691616b9ae.jpg)

![](/images/3ce67207009f9f0d.jpg)

9. 請將模擬器解鎖 (很容易忘記這一步)就可以看到程式了. 點選按鈕就可以看到"Hello! Android"字樣啦~ enjoy

![](/images/6802644e8eb41190.jpg)

![](/images/6f74bd972566de54.jpg)

![](/images/3b7de1838497b3b5.jpg)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1L5zhXVOMkH6j_hvW8X7H8RySwFbI5cAZ)
:::
