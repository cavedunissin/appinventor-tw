---
title: "App Inventor 2 指令中文化 BluetoothServer 藍牙伺服器"
---

# App Inventor 2 指令中文化 BluetoothServer 藍牙伺服器

BluetoothServer 藍牙伺服器

Bluetooth server component藍牙伺服器元件。

屬性

Secure

是否使用SSP（簡易安全配對），支援藍牙v2.1或更高版本的設備。當與嵌入式藍牙設備工作時，此屬性可能需要設置為False。(Android2.0-2.2，此屬性設置將被忽略)。

BluetoothServer.Secure : 是否使用SSP

Disconnect

BluetoothServer.Disconnect：中斷藍牙連線。

!

ReceiveSigned1ByteNumber

BluetoothServer.ReceiveSigned1ByteNumber：從所連接的藍牙裝置接收1位元組長度的有號數。

!

!

ReceiveSigned2ByteNumber

BluetoothServer.ReceiveSigned2ByteNumber：從所連接的藍牙裝置接收2位元組長度的有號數。

Available

回傳當下的Android裝置上是否可使用藍牙。

BluetoothServer.Available : 取得當下的Android裝置上是否可使用藍牙。

!

!

ReceiveSigned4ByteNumber

BluetoothServer.ReceiveSigned4ByteNumber：從所連接的藍牙裝置接收4位元組長度的有號數。

CharacterEncoding

設定收發訊息時的字元編碼。

BluetoothServer.CharacterEncoding：取得收發訊息時的字元編碼。

Set BluetoothServer.CharacterEncoding：設定收發訊息時的字元編碼。

!

ReceiveSignedBytes(number numberOfBytes) 

BluetoothServer.ReceiveSignedBytes：從所連接的藍牙裝置接收多個有號位元組值。如果numberOfBytes小於 0，將持續讀取直到收到一個界定字元為止。

!

!

DelimiterByte

呼叫 ReceiveText、ReceiveSignedBytes、ReceiveUnsignedBytes 等函數時，當引數numberOfBytes 為負值，須使用界定字元(Delimiter Byte)當資料串結尾。 

BluetoothServer.DelimiterByte：取得界定字元。

Set BluetoothServer.DelimiterByte：設定界定字元。

ReceiveText(number numberOfBytes)

BluetoothServer.ReceiveText：從所連接的藍牙裝置接收一個字串。如果numberOfBytes小於 0，將持續讀取直到收到一個界定字元為止。

!

!

ReceiveUnsigned1ByteNumber

BluetoothServer.ReceiveUnsigned1ByteNumber：從所連接的藍牙裝置接收1位元組長度的無號數。

Enabled 

本項需設為真，才能使用藍牙。

BluetoothServer.Enabled：取得藍牙用戶端現在是否可使用(boolean)

!

ReceiveUnsigned2ByteNumber

BluetoothServer.ReceiveUnsigned2ByteNumber：從所連接的藍牙裝置接收2 位元組長度的無號數。

!

!

HighByteFirst

2 及 4 位元組數值是否應先從最高位元開始傳送，確認通訊裝置的文件說明，應能與 app適當通訊，Big-endian俗稱為高位元組資料優先的排序方式。 

BluetoothServer.HighByteFirst：取得高位元組資料優先的排序方式。 

Set BluetoothServer.HighByteFirst：設定高位元組資料優先的排序方式。 

ReceiveUnsigned4ByteNumber

BluetoothServer.ReceiveUnsigned4ByteNumber：從所連接的藍牙裝置接收4 位元組長度的無號數。

!

!

ReceiveUnsignedBytes(number numberOfBytes) 

BluetoothServer.ReceiveUnsignedBytes：從所連接的藍牙裝置接收多個無號位元組值。如果numberOfBytes小於 0，將持續讀取直到收到一個界定字元為止。

IsAccepting

代表本BluetoothServer 元件是否允許BluetoothClient的連線要求。

BluetoothServer.IsAccepting：取得是否允許BluetoothClient的連線要求。

!

!

Send1ByteNumber(text number) 

BluetoothServer.Send1ByteNumber：對已連接的藍牙裝置發送1位元組長度的數字。

IsConnected

是否已建立藍牙連線。

BluetoothServer.IsConnected：取得是否已建立藍牙連線。

!

!

Send2ByteNumber(text number) 

BluetoothServer.Send2ByteNumber：對已連接的藍牙裝置發送2位元組長度的數字。

事件

ConnectionAccepted

when BluetoothServer.ConnectionAccepted : 當藍牙連線要求已被接受時呼叫本事件。

!

Send4ByteNumber(text number) 

BluetoothServer.Send4ByteNumber：對已連接的藍牙裝置發送4位元組長度的數字。

!

!

方法

AcceptConnection(text serviceName)

BluetoothServer.AcceptConnection：接受SSP的連接請求。

SendBytes(list list) 

BluetoothServer.SendBytes：對已連接的藍牙裝置發送位元組清單，即byte array。

!

!

SendText(text text) 

BluetoothServer.SendText：對已連接的藍牙裝置發送字串。

AcceptConnectionWithUUID(text serviceName, text uuid) 

BluetoothServer.AcceptConnectionWithUUID：接收由指定UUID 發起的連線要求。

!

!

StopAccepting

BluetoothServer.StopAccepting：不再接收外部連線要求。

BytesAvailableToReceive()

BluetoothServer.BytesAvailableToReceive：回傳在不塞車情況下的可接收位元組數（估計值）。

!

!
