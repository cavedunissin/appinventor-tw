---
title: "[App Inventor x Lego EV3 robot] Sensor panel"
---

# [App Inventor x Lego EV3 robot] Sensor panel

## Introduction

This project will demonstrate how to update Lego EV3’s 3 color, ultrasonic and touch sensor status on your AI2 screen.

Notice: You don’t have to write any program for EV3, just power it on and pair with your Android phone. App Inventor’s EV3 components are talking with Lego EV3 brick with a special protocol called[ Lego EV3 Direct Command](https://le-www-live-s.legocdn.com/sc/media/files/ev3-developer-kit/lego%20mindstorms%20ev3%20communication%20developer%20kit-f691e7ad1e0c28a4cfb0835993d76ae3.pdf?la=en-us). These commands are actually byte arrays which  can be executed directly by Lego EV3 brick.

[App Inventor Gallery of this project](https://ai2.appinventor.mit.edu/?galleryId=5418849951023104)

### Hardware

#### Lego EV3 Robot Sensors

    Lego EV3 Robot has 5 different kinds of sensors, including:

1. Color Sensor: return light level (0-100) or color code of object ahead.
1. Ultrasonic Sensor: return distance (cm/inch).
1. IR Sensor: return IR message from IR controller(text and number).
1. Touch Sensor: return whether it is pressed or not(logic).
1. Gyroscopic Sensor: return robot’s rotational motion and changes in its orientation(number). Angle mode measures angles with an accuracy of +/- 3 degrees Gyro mode has a maximum output of 440 degrees/second. Sample rate of 1 `kHz`.

![](/images/986969ee5dd33680.png)

Figure 1. Lego EV3 core components

Note: There are encoders within EV3’s motors. We’ve included the GetTachoCount function in EV3Motors component. We will discuss this function in later topics.

Power on your EV3 and pair it with you Android phone (default key: 1234). You can check whether robot’s EV3 is on by the bluetooth icon at the upper-left screen corner.

### App Inventor

    This app will update Lego EV3’s sensor value (color sensor, touch sensor and ultrasonic sensor) value on screen.

#### Designer

    Please add these components and place them as shown in Figure 2. Details please refer to Table 1.  

    Figure 2.  Designer  

Table 1.  Required components of this project

![](/images/491f8ba4eadc9851.png)

#### Blocks

STEP1 Preparation

First we need to set `ListPicker1.Elements` to `BluetoothClient1.AddressAndNames`, therefore we can choose the paired EV3 brick in this `ListPicker`.

In `ListPicker1.Elements.AfterPicking` event, we connect with what we chose (`ListPicker.Selection`). If connect successfully, then activate `Clock.Timer` and set `Screen.Title` to “Connected”.

![](/images/bb4505e879924e10.png)

Figure 3. Use listpicker to select paired bluetooth device.

STEP2  Show sensor value regularly

In `Clock1.Timer` event, we are polling sensors status 5 times per second. Then use each sensor component’s related function to get sensor status. For ultrasonic and color sensor, we simply show the value  directly on Textbox. And we have one special button to change its background color according to whether the touch sensor is pressed or not.

![](/images/d48c7c5d3acea6ba.png)

Figure 4. Updating sensor value 5 times per second

STEP3   Disconnect

When `Button_Disconnect` is pressed(`Button_Disconnect.Click` event), we ask `BluetoothClient` to disconnect from EV3 brick, disable Clock Timer and set related message on Screen title.

![](/images/573a52c4585e8f6a.png)

Figure 5. Disconnect from bluetooth device

### Play

    You must pair with your EV3 robot first, then press its power button and check EV3’s BT is switched on. Press the [Choose your EV3] listpicker and choose the name of the paired EV3, you should see varying number on your screen. Try to press Lego EV3’s touch sensor to check whether the button has been red or not~

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1GVdwd0LXyfGRIB4X94uXFuQurdwWuUo6)
:::
