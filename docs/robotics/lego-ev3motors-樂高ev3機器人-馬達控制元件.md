---
title: "Lego Ev3motors 樂高EV3機器人-馬達控制元件"
---

# Lego Ev3motors 樂高EV3機器人-馬達控制元件

EV3機器人-馬達控制元件

EV3馬達可用來製作各式各樣有趣的機械裝置，其中最常見的用途就是使用兩個馬達來製作雙輪差速機器人 (differential drive platform)，進而控制兩輪速差之後來決定機器人要前進、左轉或右轉。

範例：[[Android手機按鈕控制EV3機器人](https://wp.me/p3T9Qk-4WM)]

RotateIndefinitely

馬達持續轉動

![](/images/eb1bda9446b76b5c.png)

RotateSyncDuration

讓兩個馬達在指定時間同步轉動。在此同步的定義為，如某一馬達因外力而減速時，另一顆馬達可根據編碼器讀數而降低轉速。

註：馬達應該只會受到影響而變慢，應該不會變快啦...

`turnRatio`參數代表馬達的轉彎百分比(或稱舵向)，數值範圍為 -100~100之間的整數。0代表直走，-100代表原地左轉，100代表原地右轉。請注意正負號所代表的轉彎方向與您機體組裝方式有關。

![](/images/9f746f6618ddc076.png)

事件

TachoCountChanged

當編碼器讀數改變時，呼叫本事件

RotateSyncTachoCounts

讓兩個馬達在指定編碼器值(單位:度)同步轉動

![](/images/7acdb512fa23923d.png)

![](/images/c23f4984ed70ca14.png)

方法

在各方法中常見的參數為 power，此為-100~100 之間的整數直，

請注意樂高對於 power 100 的定義為每秒轉動 900度，

`getTachoCount`

讀取編碼器讀數，單位為度 (degree)

RotateSyncIndefinitely

讓兩個馬達持續同步轉動

![](/images/6988490292b0cc0f.png)

![](/images/fabbeb1644767758.png)

Stop

馬達停止轉動，並可由 `useBrake` 參數設定是否使用剎車(施加反向電流讓馬達立刻停下)，true為啟動，false為關閉

ResetTachocount

編碼器讀數歸零

![](/images/1830cd433b9c5dcc.png)

![](/images/f95c0f378e2af217.png)

TogglePolarity

設定馬達與當下轉動之相反方向轉動

RotateInDistance

讓馬達轉動指定距離，需在屬性中指定輪徑才可得到正確的結果。距離與輪徑單位皆為公分

![](/images/e724ac0ce60d3798.png)

![](/images/45c1609e50d77801.png)

`BluetoothClient`

設定本元件所連結的`BluetoothClient`元件，也就是EV3主機。

RotateInDuration

讓馬達轉動指定時間，單位為毫秒

![](/images/ea9348e12aaf4f1e.png)

![](/images/24fd6d057707b8a1.png)

EnableSpeedRegulatioin

設定是否要控管馬達轉速，true為啟動，false為關閉

![](/images/67e050d312d30ed1.png)

RotateInTachoCounts

讓馬達轉動指定編碼器值，(單位:度)。例如在 `tachoCounts` 欄位指定 3000 就會讓馬達轉動 3000度，也就是8圈多。

ReverseDirection

設定是否要反向轉動，true為啟動，false為關閉

![](/images/d67b2656ed2323c9.png)

![](/images/2e235856ecddd0de.png)

StopBeforeDisconnect

讀取/啟動斷線之前是否停止馬達，true為啟動，false為關閉

![](/images/12ff6ddae69b194a.png)

TachoCountChangeEventEnable

讀取/啟動編碼器讀數改變事件，true為啟動，false為關閉

![](/images/0957b61c02ff351a.png)
