---
title: "查詢博客來書籍資料 Web元件"
---

# 查詢博客來書籍資料 Web元件

能查 Facebook  粉絲頁，那麼也可以查博客來網路書店嗎？當然可以！本範例要告訴您如何使用 `Web` 元件去查詢一筆博客來網路書店搜尋結果，可指定搜尋關鍵字與搜尋筆數。本範例為雲林科技大學趙同學完成，謝謝囉。以下是程式執行結果：

主要結果都在 `Web.GotText` 事件中來處理，取得的內容會以 `responseContent` 這個事件變數來回傳，就是本網頁原始碼。我們會取出第一筆資料之後，取得書名、出版社與出版日期這三筆資料。

一筆書籍的搜尋資料會從 &lt;div class="input_buy"&gt; 這個標籤開始，您可以看看一筆資料裡面有什麼東西。以下是 Web.GotText 事件內容，就是不停地分割再分割。直到找到對應的內容為止。例如書名會出現在第一個  title = 這個字串後面。出版日期與出版社則是跟在 mid_publish 這個字串後面，仔細找找就可以找到。本文的做法比較基礎，您可以改用 Web 元件的 HtmlTextDecode方法來試試看喔！

![](/images/bb35a562316d72e8.png)

![](/images/d4bce354cbbb184d.png)

一筆博客來網路書店的搜尋語法會長這樣：

[https://search.books.com.tw/exep/prod_search.php?key=android&amp;cat=BKA](https://search.books.com.tw/exep/prod_search.php?key=android&cat=BKA)

其中搜尋的關鍵字為 `android`，類別為 BKA ，就是圖書。

我們要使用 `Web.Get` 來取回該網頁內容，每個網站的原始碼格式不依樣，您可以點選以上連結再檢視網頁原始碼即可，博客來是用HTML，之前玩過的[ Facebook 取得粉絲頁按讚數](https://www.appinventor.tw/fb_likes)則是 JSON。

首先在按下 `Button` 時，把 `TextBox` 的內容塞進 Url 中，再用 `Web` 元件去取得網頁內容即可。(請注意在此變數名稱 json 只是初步使用，本範例並非為 json格式)。

![](/images/06ea66b3c9e695d3.png)

![](/images/99ba7379e8562395.png)

![](/images/b2530e9924c3c985.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/10aaN0xvcQ8kihtTg4swx7-WwPeT985Tq)
:::
