---
title: "[App Inventor and Arduino] Lesson 1: LED Blink"
---

# [App Inventor and Arduino] Lesson 1: LED Blink

Continuing from last [[App Inventor and Arduino: Lesson 0: App Inventor sending message to Arduino through Bluetooth]](https://blog.cavedu.com/appinventor-%E5%9C%96%E5%BD%A2%E5%8C%96android/appinventorandarduinowithbluetooth/). This topic is going to introduce how to use your Android phone to control Arduino's LED blinking, via Bluetooth of course.

Below are all lessons of how to interact with your Arduino with App Inventor, just try it~

SOURCE CODE PLEASE CLICK ME

<div class="video-wrapper"><iframe src="https://www.youtube.com/embed/_GhtpDEe5lY" title="YouTube video" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

Part List

1. Android phone (I think 1.6 above are all OK).

2. Arduino and Arduino compatible board (We use Arduino MEGA2560, but Arduino UNO is 100% OK)

3. Bluetooth module (We use JY-MCU04 or JY-MCU05)

![](/images/6ddcf94160c84126.png)

4. Breadboard, x1

5. 220 ohm resistor, x1

6. LED, x1

Hardware connection:

First, please connect the Bluetooth module to your Arduino board, since we are using SoftwareSerilal library, we are noe using RX/TX of Arduino anymore (digital pin #0, #1)please connect module's RX pin to Arduino's digital pin #11, and module's TX pin to Arduino's digital pin #10. 

And for LED, you can use onboard LED directly or connect another LED to Arduino digital pin #13.

App Inventor Designer:

Quite easy interface with one of one `ListPicker` and two `Button` components. And one Bluetooth client components for Bluetooth communication. Please check the description below:

1. BTList (LIstPicker): To show all the paired devices. The app will connect to the device that user selected.

2. LEDTurnOn (`Button`): To send out Bluetooth message( char 'a' and 'b').

3. Disconnect (`Button`): Disconnect from Arduino.

How to play:

First you must pair the Bluetooth module with your Android phone. After you connect all the hardware, you can see that the Bluetooth module's red LED is flashing, means ready for connecting. Then please open your Android phone's Bluetooth setting page (which should under Settings... , differs on each phone), click the name of your module (something like HC-05). Please enter 1234 (or 0000) when there is a prompt asking the paring key. Done~

There is only BTList which is enabled when you first open the app. Please click BTList, it will show all paired Bluetooth devices on your phone(image below).

![](/images/3a510c716dc46f8a.png)

Please click the name of your module, it should take 1~2 seconds to connect and back the main screen. You can see that the [LED Turn On] button is now clickable and the module's LED is keep lighted up. Just click the button, the LED on Arduino will light up and the button's text will become `LED Turn Off`. Click again will turn off the LED and switch back the button text. 

Please click the [Disconnect] button when you don't want to play anymore, this will disconnect the connection of your phone and bluetooth module and the module's LED will flashing again.

App Inventor Blocks:

STEP1: Within `Screen1.Initialize` event, we set that only BTList is enabled, other two button are both disabled. It enforce the user must to select the device they want to use, otherwise sending out Bluetooth message without connecting will cause error on your screen (annoying...).

STEP2: Within `ListPicker1.BeforePicking` event, we set the `BTList.Elements` to `BluetoothClient1.AddressAndNames`. Therefore we can put paired devices pist into this `ListPicker`.

STEP3: Within ListPicker1.AfterPicking event, we first use an if statement to check whether the connection is established (BluetoothClient1.Connect -&gt; BTList.Selection). If yes, then flip two buttons to be enabled, BTList to be disabled. (You CAN NOT connect again while you are connected, right? )

STEP4:

The key of this app is that when LEDTurnOn Button is clicked(`LEDTurnOn.Click` event), the phone will send out a character 'a' to Arduino through Bluetooth(`BluetoothClient1.SentText`), at the time the Arduino LED should light up! Meanwhile. the text of the button is changed to `LED Turn Off`. 

When click the button again, it will send out a 'b' to Arduino, which turn off the Arduino LED and change the button text back to `LED Turn On`. We use an if statement to check LEDTurnOn button's text to decide which character to be sent, you can change this condition to whatever you like, of course.

STEP5: Click Disconnect button will disconnect the connection of your phone and bluetooth module. And flip all visible components to their initial settings.

Arduino sketch:

Arduino code is quite straightforward as well. First import necessary libraries: SoftwareSerial and Wire, and define digital pins 11, 10 as RX, TX pins.

In setup(), we set the communication speed of Serial Monitor (USB, 9600) and Arduino (Bluetooth, 57600). Then set Arduino's digital pin #13 to output since we have a LED on it.

There are much thing to do in loop(), first we use if ((insize=(I2CBT.available()))&gt;0 ) to check whether there is an incoming mesage. If yes, then use Serial.print(cmmd[i] = char(I2CBT.read())); to show what Arduino get on Serial Monitor (note: char(I2CBT.read())) is to transfer what Arduino read into char format). 

After that is a switch case, we use the first char Arduino read (cmmd[0] ) to decide whether to turn on or off the LED. If it is 97 ('a' in ASCII code), then light up Arduino's LED using digitlaWrite(13,HIGH); statement. and if it is 98 ('b' in ASCII code), then turn off the LED using digitlaWrite(13, LOW); . Under this structure, you can add as many case as you like, for example you can add more button and more LEDs and use switch cases to play with them. don't forget to use different numbers!

Back to  App Inventor, you can change the trigger event form button to other components such as sensors or Google Speech recognize services. Using two exclusive conditions to send out two instructions, you don't have to modify Arduino's sketch at all !

![](/images/a3368c718b87a55a.png)

#include &lt;SoftwareSerial.h&gt;#include &lt;Wire.h&gt;//import necessary libraries: SoftwareSerial, Wire  SoftwareSerial I2CBT(11,10);//define PIN11 and PIN10 as RX and TX void setup() {   Serial.begin(9600); //set USB baudrate: 9600   I2CBT.begin(57600);     //BT baudrate: 57600(Warning!! baudrate of each BT module may differ, 

 //please check the data sheet first!!

 pinMode(13, OUTPUT); //set pin 13 as output, where we put a LED }void loop() {   byte cmmd[20];   int insize;   while(1){     if ((insize=(I2CBT.available()))&gt;0){ //read BT incoming message       Serial.print("input size = ");       Serial.println(insize);       for (int i=0; i&lt;insize; i++){         Serial.print(cmmd[i]=char(I2CBT.read()));         Serial.print(" ");       }    }     switch (cmmd[0]) { //read the first character     case 97: //97 is 'a' in ASCII CODE       digitalWrite(13,HIGH); //LED light up       break;      case 98: //97 is 'b' in ASCII CODE       Serial.println("Get b");       digitalWrite(13,LOW); //LED off       break;     } //Switch   } //while }//loop

App Inventor light up Arduino LED
