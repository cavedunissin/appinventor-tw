---
title: "Photo analysis with Microsoft Congitve Services, using Makeblock CamVision extension"
---

# Photo analysis with Microsoft Congitve Services, using Makeblock CamVision extension

This is a simple project combining App Inventor and[ Microsoft Cognitive Services :Computer Vision API](https://www.microsoft.com/cognitive-services/en-us/computer-vision-api). The app can upload a picture to Microsoft Cognitive Services :Computer Vision API after the photo is taken, then get the information below:

- Description
- Foreground color
- Background color 
- tags (json format, can easily put into Listpicker, listview or spinner)

Thanks for[ CamVision extension by Makeblock](https://learn.makeblock.com/en/user-makeblock-computer-vision-extension-for-app-inventor/), they also have another extension for their `mBot` robot, you should try!

Notice：

1. This project can only work on [MIT App Inventor test server](http://extension-test.appinventor.mit.edu/), there will be error when importing to official App Inventor server.
1. Your phone's camera will open when the [Prepare] button is pressed (although you can't see a preview, but it is open already). Other program like QRcode scanner which will also use camera will now be unable to use. Please close this app first then use other camera-related apps.

The photo we use, you can see besides a cat laying on a small table, there are many obstacles in the background, which makes it quite difficult to separate the main object(`cat`) and remains. 

### How to

Please import[ Makeblock's CamVision extension](http://appinventor.makeblock.com/com.makeblock.appinventor.CamVision.aix) into your App Inventor project or import our sample project directly.

#### Designer

1. `Button_Prepare`: Click to open camera, set Api key.
1. `Button_Photo`: Click to take picture.
1. `Label`: Show result from Microsoft Computer Vision API, including description, foreground color, background color.
1. `ListView`: Show result from Microsoft Computer Vision API: tags. You can put them into spinner or listpicker instead.
1. CamVision:Upload picture to Microsoft Computer Vision API and get the results.

The result:

- Description(a cat laying on a bed)
- Foreground color (grey)
- Background color (grey)
- tags (indoor, cat, wall, laying)

#### Blocks

Step1：

Declare variable: CVApiKey for the Key value we get from Microsoft.

Click `Button_Prepare` will open the camera, prepare API key and show a `True` on your `Screen.title` when the camera is successfully opened.

Then click `Button_Photo` to take a picture (thie app will not show what you've take on the screen). It will also show a `True` on your `Screen.title` when the picture is successfully taken.

#### Apply for API Key of Microsoft Cognitive Services

Please log in [Microsoft Conitive Services](https://www.microsoft.com/cognitive-services/) main wesite with your Microsoft account (MSN is still working, haha~).

Please click APIs -&gt; Computer Vision, finally click Getting Started for free。

STEP2：

After the picture is taken, `CamVision.AfterPictureTaken` event will start and upload the picture to [Microsoft Conitive Services](https://www.microsoft.com/cognitive-services/) (SubmitPictureForComputerVision).

After that is `CamVision.AfterComputerVisionResult` event, and give back the information we want. You can try get another information such as AnalyzeColor and FaceDetection.

- Description: DescriptionFromCV

- ForegroundColor: ForegroundColorNameFromCV
- `BackgroundColor`: BackgroundColorNameFromCV
- tags TagsFromCV

Please notice that is you give a wrong Api key value (either typing error or wrong API key), this app will not get the correct information.

![](/images/9d01eb36d2cf3288.png)

Please check Computer Vision, you can see the limit of free trail is 5,000 transactions per month, 20 per minute (quite enough I think).

Done, you can the there are two Keys under Computer Vision section. Please click Show, then copy the Key value in to your App Inventor project (CVCpiKey variable). Both `Key1` and `Key2` are ok to use.

Click Show Quota to check how many call you've used.

::: info 相關範例檔案（Google 雲端硬碟）
此區塊原本嵌入了 Google 雲端硬碟資料夾：[點此開啟雲端資料夾](https://drive.google.com/drive/folders/1l9PHCOMezREok8j-yzroQu4OqajWzxBN)
:::
