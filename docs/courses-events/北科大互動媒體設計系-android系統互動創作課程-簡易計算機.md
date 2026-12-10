---
title: "簡易計算機"
---

# 簡易計算機

說明:運用`TextBox`撰寫能運算加減乘除的簡易計算機。

注意事項:防止除法時分母數輸入0或輸入為空。

此篇整合同學運用不同方式所呈現的簡易計算機。

程式碼與模擬器畫面:

![](/images/82d9fd64cfd84ed1.jpg)

![](/images/b1426232d143156c.png)

![](/images/a954a7bc10f863c7.jpg)

由上下兩個`TextBox`輸入數字，按下四則運算`Button`，將結果顯示於`Label`。

![](/images/6c5253405840cc8f.jpg)

使用`Notifier`跳出提示，避免輸入為空或是運算除法時分母為0。

延伸功能:清空。

![](/images/3c6e0a060915f79d.png)

利用按鈕變色整合enter運算，同樣使用`Notifier`避免除法分母為0。

![](/images/77d035ddd9cc9fa0.png)

![](/images/7e7b0400a723b6f8.jpg)

![](/images/c6f0eecf8135cf8e.jpg)

延伸其他運算:

除了基本的加減乘除之外，套用數學公式運算出開根號、正弦、餘弦等。

![](/images/ca609e75b8b61581.jpg)

多了一個輸入運算子的`TextBox`，並用一個按鈕整合所有運算，其程式碼如下:

![](/images/bfe8ea67c5d82c8b.jpg)

![](/images/d2de3285da7fb670.jpg)

![](/images/533e3c9885f1a36d.jpg)

將手動輸入轉換為全按鈕式運算

![](/images/4c56d929198356b9.jpg)

![](/images/1a482d8d82445e2f.png)

![](/images/4cdf08f86c68498c.png)

![](/images/a5748a3b9eac7a29.png)

以下列舉其中一種程式寫法:

1. 初始值設定

    `Temp_Imput`：設定輸入之暫存檔。 

    Final：執行功能後知暫存檔。 

    Slect：判斷加減乘除之判斷識別。

    dot：判斷是否有使用小數點之識別。

![](/images/a84d5152c28e725c.jpg)

2. 小數點

    由於一開始在設定函式判斷時，已將dot的初始值設為0，以代表目前Label畫面未使用小數點，

    確定Label未使用小數點時，則判斷`Label`的Imput是否有數值，有數值則加一個小數點，

    定且在結束回圈時將dot設為1，以代表Label已有使用小數點，因此再次點擊小數點dot鍵則會沒有反應。

![](/images/9511358680535f1d.jpg)

3. 數字鍵

  首先判斷是否有使用小數點，有使用小數點直接在Lable上加上數字，

  反之則判斷是否為0，如果Label view為0，則直接顯示數字1，反之如果已有數字，則往後加上1；

  其它數字鍵0~9依此類推設計。

![](/images/562820cf4655a711.jpg)

4. 運算

   加減乘除之功能，以加法做解釋，其它依此類推：

   當在做加減乘除時，首先先將dot設為0，以便後續可以做其他小數點的運算，

   而加減乘除則以Slect的判斷式來作運算，Slect等於1時作加法，Slect等於2時做減法，

   Slect等於3時做乘法，Slect等於4時做除法，另外以Final = `Temp_imput`做為傳回的值來作運算。

![](/images/517cf0146f5c6fb6.jpg)

5. 清除

    將所有設定值設為初始值

![](/images/ab24385c3a1e3bad.jpg)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/152ZSjmNSL7o8Db582HkQSOIOGhFABZob)
:::
