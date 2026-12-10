---
title: "Google Image Charts API 雲端圖表工具"
---

# Google Image Charts API 雲端圖表工具

[Google Charts API](https://developers.google.com/chart/) 與[ Image Chart API](https://developers.google.com/chart/image/docs/making_charts)是一個強大的圖表工具，可讓您輕鬆產生各樣圖表，例如折線圖、圓餅圖、雷達圖與泡泡圖等應有盡有。還可搭配程式來修正語法來動態產生圖表。前者為完整的動態網頁，後者則為較簡易的單張圖片(使用方式類似 Google Static Map)。詳細文件請參考上述連結。 

[https://chart.googleapis.com/chart?cht=p3&amp;chs=250x250&amp;chd=t:60,40,30](https://chart.googleapis.com/chart?cht=p3&chs=250x250&chd=t:60,40,30)   點選之後就是下面這張3D圓餅圖。

![](/images/e00ac7effc4a3faf.png)

[https://chart.googleapis.com/chart?chxr=0,0,46&amp;chxt=y&amp;chs=300x225&amp;cht=lc&amp;chco=3D7930&amp;chd=s:Xhiugtqi&amp;chg=14.3,-1,1,1&amp;chls=2,4,0&amp;chm=B,C5D4B5BB,0,0,0](https://chart.googleapis.com/chart?chxr=0,0,46&chxt=y&chs=300x225&cht=lc&chco=3D7930&chd=s:Xhiugtqi&chg=14.3,-1,1,1&chls=2,4,0&chm=B,C5D4B5BB,0,0,0)

則是下面的折線圖，當然表格要有愈多效果，要加入的參數就愈多。要一個個去記參數是不可能的，所以[Google 圖表精靈](https://developers.google.com/chart/image/docs/chart_wizard?hl=zh-TW) 可以幫助您快速地產生圖表。（note：Google 圖表精靈已停用...QQ）

![](/images/6fc68a27bbc437fe.png)

您只要先選擇圖表類型，再去修改各欄位的參數，最後複製右邊的超連結就可以了。輕鬆愉快。

![](/images/1fd58abc08749fd4.png)

程式設計相當簡單，就是使用 `WebViewer` 元件去載入 Google Chart API 來顯示圖表。並透過`TextBox` 搭配按鈕來達到互動效果。首先`WebViewer` 元件會先載入 [https://chart.googleapis.com/chart?cht=p3&amp;chs=320x320&amp;chd=t:10,10,10 ](https://chart.googleapis.com/chart?cht=p3&chs=320x320&chd=t:10,10,10) 作為初始畫面。

接著把三個`TextBox` 的內容搭配", "逗號組合成一個字串s，再把 s 塞到語法中的 `chd=t`: 之後就完成了。chd 就是chart data 的意思。Google Chart API 會自動根據三個數字去調整比例，您不需要將三個數字去湊到100%。

![](/images/7c16360fdb39d8d3.png)

![](/images/b38d4fd922ae21b9.png)

![](/images/789f263569c18891.png)

App Inventor 2 版本

![](/images/a3963b947544cf42.png)

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1q72DhUkOA8rWG0wfJ6m_BQupxraKFgC-)
:::
