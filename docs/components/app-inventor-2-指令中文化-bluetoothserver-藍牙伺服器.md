---
title: "App Inventor 2 指令中文化 BluetoothServer 藍牙伺服器"
---

# App Inventor 2 指令中文化 BluetoothServer 藍牙伺服器

`BluetoothServer` 藍牙伺服器

Bluetooth server component藍牙伺服器元件。

屬性

Secure

是否使用SSP（簡易安全配對），支援藍牙v2.1或更高版本的設備。當與嵌入式藍牙設備工作時，此屬性可能需要設置為False。(`Android2`.0-2.2，此屬性設置將被忽略)。

`BluetoothServer.Secure` : 是否使用SSP

Disconnect

`BluetoothServer.Disconnect`：中斷藍牙連線。

![](/images/a95fe6eca737aea5.png)

ReceiveSigned1ByteNumber

`BluetoothServer.ReceiveSigned1ByteNumber`：從所連接的藍牙裝置接收1位元組長度的有號數。

![](/images/1f65ce6e73b9c6c8.png)

![](/images/7e177ba36f617aaa.png)

ReceiveSigned2ByteNumber

`BluetoothServer.ReceiveSigned2ByteNumber`：從所連接的藍牙裝置接收2位元組長度的有號數。

Available

回傳當下的Android裝置上是否可使用藍牙。

`BluetoothServer.Available` : 取得當下的Android裝置上是否可使用藍牙。

![](/images/1cb2d139424d354e.png)

![](/images/1abb054ed4c11818.png)

ReceiveSigned4ByteNumber

`BluetoothServer.ReceiveSigned4ByteNumber`：從所連接的藍牙裝置接收4位元組長度的有號數。

CharacterEncoding

設定收發訊息時的字元編碼。

`BluetoothServer.CharacterEncoding`：取得收發訊息時的字元編碼。

Set `BluetoothServer.CharacterEncoding`：設定收發訊息時的字元編碼。

![](/images/8b394ce1c2844ed0.png)

ReceiveSignedBytes(number `numberOfBytes`) 

`BluetoothServer.ReceiveSignedBytes`：從所連接的藍牙裝置接收多個有號位元組值。如果`numberOfBytes`小於 0，將持續讀取直到收到一個界定字元為止。

![](/images/50a277ef42dd4eb5.png)

![](/images/dd5737e0a41ad33a.png)

DelimiterByte

呼叫 ReceiveText、ReceiveSignedBytes、ReceiveUnsignedBytes 等函數時，當引數`numberOfBytes` 為負值，須使用界定字元(Delimiter Byte)當資料串結尾。 

`BluetoothServer.DelimiterByte`：取得界定字元。

Set `BluetoothServer.DelimiterByte`：設定界定字元。

ReceiveText(number `numberOfBytes`)

`BluetoothServer.ReceiveText`：從所連接的藍牙裝置接收一個字串。如果`numberOfBytes`小於 0，將持續讀取直到收到一個界定字元為止。

![](/images/e8fb093337faaa1b.png)

![](/images/a4f830eb79668ad8.png)

ReceiveUnsigned1ByteNumber

`BluetoothServer.ReceiveUnsigned1ByteNumber`：從所連接的藍牙裝置接收1位元組長度的無號數。

Enabled 

本項需設為真，才能使用藍牙。

`BluetoothServer.Enabled`：取得藍牙用戶端現在是否可使用(boolean)

![](/images/f2c11162c7ff4599.png)

ReceiveUnsigned2ByteNumber

`BluetoothServer.ReceiveUnsigned2ByteNumber`：從所連接的藍牙裝置接收2 位元組長度的無號數。

![](/images/9b996b1d4cbcfa28.png)

![](/images/fb0c999c35570274.png)

HighByteFirst

2 及 4 位元組數值是否應先從最高位元開始傳送，確認通訊裝置的文件說明，應能與 app適當通訊，Big-endian俗稱為高位元組資料優先的排序方式。 

`BluetoothServer.HighByteFirst`：取得高位元組資料優先的排序方式。 

Set `BluetoothServer.HighByteFirst`：設定高位元組資料優先的排序方式。 

ReceiveUnsigned4ByteNumber

`BluetoothServer.ReceiveUnsigned4ByteNumber`：從所連接的藍牙裝置接收4 位元組長度的無號數。

![](/images/68a014d79db6ddb5.png)

![](/images/7438548cbafaafa0.png)

ReceiveUnsignedBytes(number `numberOfBytes`) 

`BluetoothServer.ReceiveUnsignedBytes`：從所連接的藍牙裝置接收多個無號位元組值。如果`numberOfBytes`小於 0，將持續讀取直到收到一個界定字元為止。

IsAccepting

代表本`BluetoothServer` 元件是否允許`BluetoothClient`的連線要求。

`BluetoothServer.IsAccepting`：取得是否允許`BluetoothClient`的連線要求。

![](/images/fb112ecfd552c54f.png)

![](/images/3313c963bbc9d5d4.png)

Send1ByteNumber(text number) 

`BluetoothServer.Send1ByteNumber`：對已連接的藍牙裝置發送1位元組長度的數字。

IsConnected

是否已建立藍牙連線。

`BluetoothServer.IsConnected`：取得是否已建立藍牙連線。

![](/images/1062f11c226a7e69.png)

![](/images/818ed436e231aa37.png)

Send2ByteNumber(text number) 

`BluetoothServer.Send2ByteNumber`：對已連接的藍牙裝置發送2位元組長度的數字。

事件

ConnectionAccepted

when `BluetoothServer.ConnectionAccepted` : 當藍牙連線要求已被接受時呼叫本事件。

![](/images/15efe942b6a3923e.png)

Send4ByteNumber(text number) 

`BluetoothServer.Send4ByteNumber`：對已連接的藍牙裝置發送4位元組長度的數字。

![](/images/22c1b3b6f4f9f338.png)

![](/images/a0572ab0237291cc.png)

方法

AcceptConnection(text `serviceName`)

`BluetoothServer.AcceptConnection`：接受SSP的連接請求。

SendBytes(list list) 

`BluetoothServer.SendBytes`：對已連接的藍牙裝置發送位元組清單，即byte array。

![](/images/3ca31636c28a2247.png)

![](/images/6973aae3dc370e4e.png)

SendText(text text) 

`BluetoothServer.SendText`：對已連接的藍牙裝置發送字串。

AcceptConnectionWithUUID(text `serviceName`, text uuid) 

`BluetoothServer.AcceptConnectionWithUUID`：接收由指定UUID 發起的連線要求。

![](/images/973e1be83578ab36.png)

![](/images/f7ad3db24156a86c.png)

StopAccepting

`BluetoothServer.StopAccepting`：不再接收外部連線要求。

BytesAvailableToReceive()

`BluetoothServer.BytesAvailableToReceive`：回傳在不塞車情況下的可接收位元組數（估計值）。

![](/images/4857505f09fb7525.png)

![](/images/c269f4325db29633.png)
