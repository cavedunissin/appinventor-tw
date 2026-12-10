---
title: "Lego Ev3GyroSensor 樂高EV3機器人-陀螺儀感測器元件"
---

# Lego Ev3GyroSensor 樂高EV3機器人-陀螺儀感測器元件

EV3機器人- 陀螺儀感測器元件

本元件可量測感測器單軸的角速度變化，可直接用來製作二輪平衡車等體感專題。

SetAngleMode

設定為角度模式，可量測位於感測器空間中的姿態，單位為度

![](/images/db3d5ea59734dfbd.png)

SetRateMode

設定為角速度模式，可測量感測器的角速度

![](/images/932b366f6d6b6010.png)

`BluetoothClient`

設定本元件所連結的`BluetoothClient`元件，也就是EV3主機

事件

當感測器值發生變化時，呼叫本事件

![](/images/fa60331b5ed90215.png)

![](/images/b5970022ecd3ceb3.png)

Mode

讀取陀螺儀感測器現在的模式

設定陀螺儀感測器的模式，以字串指定為`rate`或`angle`，效果等同於SetAngleMode與SetRateMode這兩個副函式

方法

GetGyroValue

讀取現在的陀螺儀感測器讀數，範圍介於0~1023，-1代表無法讀取感測器

![](/images/e468ce4043900804.png)

![](/images/f4fc34fb9fc0664b.png)

SensorValueChangedEventEnabled

設定感測器值改變事件是否啟動。本項如設為 false，則SensorValueChanged事件無法使用。

![](/images/db1192f9c2b6c9d2.png)
