---
title: "Lego Ev3UltrasonicSensor 樂高EV3機器人- 超音波感測器元件"
---

# Lego Ev3UltrasonicSensor 樂高EV3機器人- 超音波感測器元件

EV3機器人- 超音波感測器元件

本元件可發出超音波，藉由偵測超音波撞到物體之後的回傳時間來計算距離，屬於非接觸式的

本元件的距離測量單位可設定為公分與英吋，回傳值約為 0~254 公分。請注意，由於超音波感測器本身的物理特性，在距離特別近(例如 &lt;15cm) 或太遠 (&gt;150cm) 會相當不準。

SetCmUnit

以公分來讀取距離

![](/images/42ed747658f01bcb.png)

SetInchUnit

以英吋來讀取距離

![](/images/d2dc496af249059a.png)

AboveRangeEventEnable

啟動或關閉超音波感測器的高於上限事件，true為啟動，false為關閉

![](/images/773891ffd01b1d4c.png)

事件

AboveRange

量測距離高於上限時，呼叫本事件

BelowRangeEventEnable

啟動或關閉超音波感測器的低於下限事件，true為啟動，false為關閉

![](/images/2660243348f46ca6.png)

![](/images/933278d3448edc49.png)

`BluetoothClient`

設定本元件所連結的`BluetoothClient`元件，也就是EV3主機

BelowRange

量測距離低於下限時，呼叫本事件

![](/images/0a0ddd61c5ea6a08.png)

![](/images/524b271157ae9c33.png)

BottomOfRange

設定用於低於下限、範圍內與高於上限等超音波感測器事件的下限

WithinRange

量測距離落於上限與下限之間時，呼叫本事件

![](/images/78e7e5c3df34c1b5.png)

![](/images/ba14a122a90ff4ec.png)

TopOfRange

設定用於低於下限、範圍內與高於上限等超音波感測器事件的上限

方法

GetDistance

讀取現在的超音波感測器讀數，回傳值範圍介於0~254，預設單位為公分，也可改為英吋。(-1代表無法讀取感測器)

![](/images/2d3c9918e6518a7c.png)

Unit

設定距離量測單位，以字串指定為`cm`或`inch`

![](/images/6e58e8211397fc35.png)

![](/images/d090909e56140aa3.png)

WithinRangeEventEnable

啟動或關閉超音波感測器的低於下限事件，true為啟動，false為關閉

![](/images/66e528c9cbed89a5.png)
