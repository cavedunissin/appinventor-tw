---
title: "使用 BLE 與 LinkIt 7697 開發板互動"
---

# 使用 BLE 與 LinkIt 7697 開發板互動

LinkIt 7697 code，可於 Arduino IDE 編譯燒錄

#include &lt;LBLE.h&gt;#include &lt;LBLEPeriphral.h&gt;// Define a simple GATT service with only 1 characteristic LBLEService ledService("19B10010-E8F2-537E-4F6C-D104768A1214"); LBLECharacteristicInt switchCharacteristic("19B10011-E8F2-537E-4F6C-D104768A1214", LBLE_READ | LBLE_WRITE);void setup() {// Initialize LED pinpinMode(LED_BUILTIN, OUTPUT);digitalWrite(LED_BUILTIN, LOW);//Initialize serial and wait for port to open: Serial.begin(9600);// Initialize BLE subsystem LBLE.begin();while (!LBLE.ready()) {delay(100);} Serial.println("BLE ready"); Serial.print("Device Address = ["); Serial.print(LBLE.getDeviceAddress()); Serial.println("]");// configure our advertisement data.// In this case, we simply create an advertisement that represents an// connectable device with a device name LBLEAdvertisementData advertisement; advertisement.configAsConnectableDevice("BLE LED");// Configure our device's Generic Access Profile's device name// Ususally this is the same as the name in the advertisement data. LBLEPeripheral.setName("BLE LED");// Add characteristics into ledService ledService.addAttribute(switchCharacteristic);// Add service to GATT server (peripheral) LBLEPeripheral.addService(ledService);// start the GATT server - it is now // available to connect LBLEPeripheral.begin();// start advertisment LBLEPeripheral.advertise(advertisement);}void loop() {delay(100);if (switchCharacteristic.isWritten()) {const char value = switchCharacteristic.getValue();switch (value) {case 1:digitalWrite(LED_BUILTIN, HIGH);break;case 0:digitalWrite(LED_BUILTIN, LOW);break;default: Serial.println("Unknown value written");break;&#125;&#125;}

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1FpdKgvxzub4Be704QH7NUmmt_uK4Egrd)
:::
