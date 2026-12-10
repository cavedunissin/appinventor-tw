---
title: "App Inventor 2 指令中文化 NxtTouchSensor 觸碰感應器"
---

# App Inventor 2 指令中文化 NxtTouchSensor 觸碰感應器

`NxtTouchSensor` 觸碰感應器

功能

`NxtTouchSensor` 元件可用來控制樂高NXT 機器人上的觸碰感應器。

屬性

`BluetoothClient`

用於通訊的`BluetoothClient` 元件，必須在Designer 中設定。

SensorPort

感應器所連接的輸入端，必須在Designer 中設定。

PressedEventEnabled

設定是否可呼叫Pressed 事件，意即觸碰感應器壓下時呼叫Pressed 事件。

`NxtTouchSensor.PressedEventEnabled`：取得是否可呼叫Pressed 事件。

Set `NxtTouchSensor.PressedEventEnabled`：設定是否可呼叫Pressed 事件。

事件

Pressed

when `NxtTouchSensor.Pressed` : 當觸摸感應器被按下時呼叫本事件。

![](/images/95976d27fd6dd8e2.png)

Released

when `NxtTouchSensor.Released` : 當觸摸感應器被放開時呼叫本事件

![](/images/c3b9a2e3c4de8d9f.png)

![](/images/5fca0aaf532e8101.png)

方法

IsPressed

`NxtTouchSensor.IsPressed` : 如果觸摸感應器被壓下了，則回傳true；反之回傳false。

ReleasedEventEnabled

設定是否可呼叫Released 事件，意即觸碰感應器壓下時呼叫Released 事件。

`NxtTouchSensor.ReleasedEventEnabled`：取得是否可呼叫Released 事件。

Set `NxtTouchSensor.ReleasedEventEnabled`：設定是否可呼叫Released 事件。

![](/images/69634afe17c65527.png)

![](/images/dee261d386cc0df7.png)
