---
title: "Micro:bit按鈕"
---

# Micro:bit按鈕

## Microbit_Button元件可用於取得BBC micro:bit的按鈕狀態與相關資訊。它可在使用者按下按鈕時發送更新，或讀取按鈕當下的狀態，一共有三種狀態：

- 

  - 0 - 放開
  - 1 - 壓下
  - 2 - 長按

### 屬性

- 

  - BluetoothDevice – 連接至micro:bit 裝置之BluetoothLE元件。

### 方法

- 

  - ReadButtonAState – 讀取micro:bit的A按鈕當下狀態。讀取成功後會自動呼叫[ButtonAStateReceived](https://iot.appinventor.mit.edu/#ButtonAStateReceived)事件。

- 

  - ReadButtonBState – 讀取micro:bit的B按鈕當下狀態。讀取成功後會自動呼叫[ButtonBStateReceived](https://iot.appinventor.mit.edu/#ButtonBStateReceived)事件。

- 

  - RequestButtonAStateUpdates – 要求更新micro:bit的B按鈕狀態。要求更新之後，每當micro:bit回報按鈕狀態改變時就會自動呼叫[ButtonAStateReceived](https://iot.appinventor.mit.edu/#ButtonAStateReceived)事件。壓下按鈕不放會使得[ButtonAStateReceived](https://iot.appinventor.mit.edu/#ButtonAStateReceived)事件的Button_State_Value為2，代表長按。

- 

  - RequestButtonBStateUpdates – 要求更新micro:bit的B按鈕狀態。要求更新之後，每當micro:bit回報按鈕狀態改變時就會自動呼叫[ButtonBStateReceived](https://iot.appinventor.mit.edu/#ButtonBStateReceived)事件。壓下按鈕不放會使得[ButtonBStateReceived](https://iot.appinventor.mit.edu/#ButtonBStateReceived)事件的Button_State_Value為2，代表長按。

- 

  - StopButtonAStateUpdates – 停止接收來自micro:bit的A按鈕更新。請注意可能會有來自裝置但尚未處理的pending updates，所以仍有可能觸發[ButtonAStateReceived](https://iot.appinventor.mit.edu/#ButtonAStateReceived)事件。

- 

  - StopButtonBStateUpdates – 停止接收來自micro:bit的B按鈕更新。請注意可能會有來自裝置但尚未處理的pending updates，所以仍有可能觸發[ButtonBStateReceived](https://iot.appinventor.mit.edu/#ButtonBStateReceived)事件。

### 事件

- 

  - ButtonAStateReceived – 執行完[讀取](https://iot.appinventor.mit.edu/#ReadButtonAState)或[要求更新](https://iot.appinventor.mit.edu/#RequestButtonAStateUpdates)等操作之後，會自動呼叫本事件來取得代表按鈕狀態的數字。

    - 參數：:

      - Button_State_Value ([數字](/components/app-inventor-2-指令中文化-數學-math-指令區)) — micro:bit的A按鈕狀態，0代表放開、1代表壓下，2代表長按。

- 

  - ButtonBStateReceived – 執行完[讀取](https://iot.appinventor.mit.edu/#ReadButtonBState)或[要求更新](https://iot.appinventor.mit.edu/#RequestButtonBStateUpdates)等操作之後，會自動呼叫本事件來取得代表按鈕狀態的數字。

    - 參數：

      - Button_State_Value ([數字](/components/app-inventor-2-指令中文化-數學-math-指令區)) — micro:bit的B按鈕狀態，0代表放開、1代表壓下，2代表長按。
