# Mobile Deployment Guide (Capacitor)

**Complete guide for deploying your Supabase app to iOS and Android using Capacitor**

---

## Overview

This guide covers deploying your web app to mobile platforms:
- **iOS:** App Store (iPhone/iPad)
- **Android:** Google Play Store

We'll use **Capacitor** by Ionic - it wraps your web app in a native container.

**Prerequisites:**
- Working web app (Supabase + vanilla JS)
- macOS (for iOS development)
- Xcode (for iOS)
- Android Studio (for Android)

---

## Part 1: Install Capacitor

### Step 1: Add Capacitor to Your Project

```bash
# Install Capacitor CLI and core
npm install @capacitor/core @capacitor/cli

# Initialize Capacitor
npx cap init
```

**Prompts:**
- **App name:** Your App Name (user-facing)
- **App ID:** com.yourcompany.yourapp (reverse domain, e.g., com.acme.gifto)
- **Web asset directory:** public

This creates `capacitor.config.json`:
```json
{
  "appId": "com.yourcompany.yourapp",
  "appName": "Your App Name",
  "webDir": "public",
  "bundledWebRuntime": false
}
```

### Step 2: Add iOS and Android Platforms

```bash
# Install platform packages
npm install @capacitor/ios @capacitor/android

# Add platforms (creates native projects)
npx cap add ios
npx cap add android
```

This creates:
- `ios/` - Xcode project
- `android/` - Android Studio project

---

## Part 2: Configure Capacitor

### Update capacitor.config.json

```json
{
  "appId": "com.yourcompany.yourapp",
  "appName": "Your App Name",
  "webDir": "public",
  "bundledWebRuntime": false,
  "server": {
    "androidScheme": "https",
    "iosScheme": "https",
    "hostname": "app.yourapp.com"
  },
  "plugins": {
    "SplashScreen": {
      "launchShowDuration": 2000,
      "backgroundColor": "#ffffff",
      "showSpinner": false
    }
  }
}
```

**Important:** Using HTTPS scheme prevents CORS issues with Supabase.

### Add Required Plugins

```bash
# Status bar styling
npm install @capacitor/status-bar

# Keyboard handling
npm install @capacitor/keyboard

# App info
npm install @capacitor/app

# Storage (for persistent data)
npm install @capacitor/preferences
```

---

## Part 3: Build and Sync

### Build Your Web App

```bash
# Your web assets must be in public/ directory
# If using a build step:
# npm run build

# Sync web assets to native projects
npx cap sync
```

**What `cap sync` does:**
1. Copies `public/` to native projects
2. Updates native dependencies
3. Updates Capacitor plugins

**Run this after:**
- Changing web code
- Adding/removing plugins
- Updating Capacitor

---

## Part 4: iOS Deployment

### Prerequisites

- macOS computer
- [Xcode](https://apps.apple.com/us/app/xcode/id497799835) installed (free)
- [Apple Developer Account](https://developer.apple.com) ($99/year)

### Step 1: Open iOS Project

```bash
npx cap open ios
```

This opens Xcode.

### Step 2: Configure iOS Project

**In Xcode:**

1. **Select project** (top of sidebar)
2. **General tab:**
   - **Display Name:** Your App Name (shown on home screen)
   - **Bundle Identifier:** com.yourcompany.yourapp (must match App ID)
   - **Version:** 1.0.0
   - **Build:** 1
   - **Deployment Target:** iOS 13.0 or higher

3. **Signing & Capabilities:**
   - **Team:** Select your Apple Developer team
   - **Automatically manage signing:** ✅ Checked
   - Xcode will create provisioning profiles

### Step 3: Add App Icons

**Required sizes:** 20x20, 29x29, 40x40, 58x58, 60x60, 76x76, 80x80, 87x87, 120x120, 152x152, 167x167, 180x180, 1024x1024

**Easy way:** Use [appicon.co](https://appicon.co) or [makeappicon.com](https://makeappicon.com)

1. Upload 1024x1024 PNG
2. Download iOS package
3. In Xcode: Click **AppIcon** in Assets.xcassets
4. Drag all generated icons to appropriate slots

### Step 4: Configure Info.plist

**Add required permissions:**

Right-click `Info.plist` → Open As → Source Code

```xml
<key>NSCameraUsageDescription</key>
<string>We need camera access to upload photos</string>

<key>NSPhotoLibraryUsageDescription</key>
<string>We need photo library access to upload images</string>

<key>NSMicrophoneUsageDescription</key>
<string>We need microphone access for video features</string>
```

**Only add permissions you actually use!**

### Step 5: Test on Simulator

1. **Select simulator:** iPhone 14 Pro (top toolbar)
2. **Click play button** (▶️) or press Cmd+R
3. App should launch in simulator

**Test:**
- Navigation works
- Supabase calls work
- Authentication flows
- Image uploads (if implemented)

### Step 6: Test on Real Device

1. **Connect iPhone** via USB
2. **Trust computer** on iPhone
3. **Select your device** in Xcode (top toolbar)
4. **Click play** (▶️)

**If "Untrusted Developer":**
- iPhone → Settings → General → VPN & Device Management
- Trust your developer certificate

### Step 7: Create App Store Connect Entry

1. Go to [App Store Connect](https://appstoreconnect.apple.com)
2. Click **"+"** → New App
3. Fill details:
   - **Platform:** iOS
   - **Name:** Your App Name (public-facing)
   - **Primary Language:** English
   - **Bundle ID:** Select your bundle ID
   - **SKU:** Unique identifier (e.g., yourapp-ios-001)
   - **User Access:** Full Access

### Step 8: Upload to App Store

**Create Archive:**
1. Xcode → Product → Scheme → Edit Scheme
2. Run → Build Configuration → **Release**
3. Select **"Any iOS Device"** (not simulator)
4. Product → Archive
5. Wait for archive to complete
6. Organizer window opens

**Distribute:**
1. Click **Distribute App**
2. **App Store Connect** → Next
3. **Upload** → Next
4. Select signing options (automatic) → Next
5. Click **Upload**

**Wait 5-15 minutes** for processing.

### Step 9: Submit for Review

1. App Store Connect → Your App
2. **App Information:**
   - Privacy Policy URL
   - Category
   - Content rights
3. **Pricing and Availability:**
   - Select countries
   - Set price (or free)
4. **Prepare for Submission:**
   - Screenshots (required sizes)
   - Description
   - Keywords
   - Support URL
   - Marketing URL (optional)
5. Click **Submit for Review**

**Review time:** 1-3 days typically.

---

## Part 5: Android Deployment

### Prerequisites

- [Android Studio](https://developer.android.com/studio) installed (free)
- [Google Play Console Account](https://play.google.com/console) ($25 one-time)

### Step 1: Open Android Project

```bash
npx cap open android
```

This opens Android Studio.

### Step 2: Configure Android Project

**Update `android/app/build.gradle`:**

```gradle
android {
    defaultConfig {
        applicationId "com.yourcompany.yourapp"  // Must match App ID
        minSdkVersion 22
        targetSdkVersion 33
        versionCode 1         // Increment for each release
        versionName "1.0.0"   // User-facing version
    }

    buildTypes {
        release {
            minifyEnabled false
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'
        }
    }
}
```

### Step 3: Add App Icons

**Required:** launcher icons in multiple densities

1. Right-click `res` → New → Image Asset
2. **Icon Type:** Launcher Icons (Adaptive and Legacy)
3. **Path:** Select your 512x512 PNG
4. **Trim:** Yes (if icon has padding)
5. **Resize:** 100%
6. Click **Next** → **Finish**

Icons created in:
- `res/mipmap-mdpi/`
- `res/mipmap-hdpi/`
- `res/mipmap-xhdpi/`
- `res/mipmap-xxhdpi/`
- `res/mipmap-xxxhdpi/`

### Step 4: Configure Permissions

**Update `android/app/src/main/AndroidManifest.xml`:**

```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <!-- Required for internet access (Supabase) -->
    <uses-permission android:name="android.permission.INTERNET" />

    <!-- Optional: only if you use these features -->
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/AppTheme"
        android:usesCleartextTraffic="false">  <!-- Force HTTPS -->

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTask"
            android:configChanges="orientation|keyboardHidden|keyboard|screenSize|locale|smallestScreenSize|screenLayout|uiMode"
            android:theme="@style/AppTheme.NoActionBarLaunch">

            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
```

### Step 5: Test on Emulator

1. **AVD Manager:** Tools → Device Manager
2. **Create Virtual Device:**
   - Phone → Pixel 6
   - System Image → Android 13 (Tiramisu)
   - Click Finish
3. **Run app:** Click play (▶️) or press Shift+F10

**Test thoroughly:** Same as iOS testing.

### Step 6: Test on Real Device

1. **Enable Developer Options** on Android device:
   - Settings → About Phone
   - Tap "Build Number" 7 times
2. **Enable USB Debugging:**
   - Settings → Developer Options → USB Debugging
3. **Connect device** via USB
4. **Select device** in Android Studio toolbar
5. **Click play** (▶️)

### Step 7: Generate Signed APK/Bundle

**Create Keystore (first time only):**

```bash
# In android/app directory
keytool -genkey -v -keystore my-release-key.keystore -alias my-key-alias -keyalg RSA -keysize 2048 -validity 10000

# Prompts:
# Password: [create strong password]
# First and Last Name: Your Name
# Organizational Unit: Your Company
# Organization: Your Company
# City, State, Country: [your location]
```

**IMPORTANT:** Save this keystore file and password securely! You'll need it for all future updates.

**Configure signing:**

Create `android/key.properties`:
```properties
storeFile=my-release-key.keystore
storePassword=YOUR_KEYSTORE_PASSWORD
keyAlias=my-key-alias
keyPassword=YOUR_KEY_PASSWORD
```

**Add to `.gitignore`:**
```
android/key.properties
android/app/*.keystore
```

**Update `android/app/build.gradle`:**

```gradle
// Add before android block
def keystoreProperties = new Properties()
def keystorePropertiesFile = rootProject.file('key.properties')
if (keystorePropertiesFile.exists()) {
    keystoreProperties.load(new FileInputStream(keystorePropertiesFile))
}

android {
    // ... existing config

    signingConfigs {
        release {
            keyAlias keystoreProperties['keyAlias']
            keyPassword keystoreProperties['keyPassword']
            storeFile file(keystoreProperties['storeFile'])
            storePassword keystoreProperties['storePassword']
        }
    }

    buildTypes {
        release {
            signingConfig signingConfigs.release
            minifyEnabled false
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'
        }
    }
}
```

**Build App Bundle (AAB):**

```bash
cd android
./gradlew bundleRelease

# Output: android/app/build/outputs/bundle/release/app-release.aab
```

**AAB is required for Google Play (smaller downloads).**

### Step 8: Create Google Play Console Entry

1. Go to [Google Play Console](https://play.google.com/console)
2. Click **Create app**
3. Fill details:
   - **App name:** Your App Name
   - **Default language:** English (United States)
   - **App or game:** App
   - **Free or paid:** Free (or Paid)
   - Accept declarations
4. Click **Create app**

### Step 9: Complete Store Listing

**Dashboard → Store presence → Main store listing:**

1. **App details:**
   - Short description (80 chars)
   - Full description (4000 chars)
2. **Graphics:**
   - App icon: 512x512 PNG
   - Feature graphic: 1024x500 PNG
   - Phone screenshots: At least 2 (1080x1920 or similar)
   - 7-inch tablet screenshots: At least 2 (optional but recommended)
   - 10-inch tablet screenshots: At least 2 (optional)
3. **Categorization:**
   - App category
   - Tags (optional)
4. **Contact details:**
   - Email
   - Phone (optional)
   - Website (optional)
5. **Privacy policy:** URL to your privacy policy

**Save.**

### Step 10: Set Up App Content

**Dashboard → Policy:**

1. **Privacy policy:** Add URL
2. **App access:** All functionality available (or specify restrictions)
3. **Ads:** Yes/No
4. **Content ratings:** Complete questionnaire
5. **Target audience:** Select age groups
6. **Data safety:** Complete data safety form

### Step 11: Upload App Bundle

**Dashboard → Release → Production:**

1. Click **Create new release**
2. **Upload AAB:** `android/app/build/outputs/bundle/release/app-release.aab`
3. **Release name:** 1.0.0 (1)
4. **Release notes:**
   ```
   Initial release
   - Feature A
   - Feature B
   - Feature C
   ```
5. Click **Next**
6. **Review release** → **Start rollout to Production**

**Review time:** Few hours to few days.

---

## Part 6: Update Workflow

### When You Make Changes

**1. Update web code**
**2. Test locally**

```bash
# Rebuild if needed
# npm run build

# Sync to native projects
npx cap sync
```

**3. Test on simulators/emulators**

**4. Increment version numbers:**

**iOS (Xcode):**
- Version: 1.0.0 → 1.0.1 (user-facing)
- Build: 1 → 2 (must increment)

**Android (build.gradle):**
```gradle
versionCode 2         // Increment (was 1)
versionName "1.0.1"   // Update version
```

**5. Build and upload:**
- iOS: Archive → Upload
- Android: `./gradlew bundleRelease` → Upload AAB

---

## Part 7: Environment Variables in Mobile

### Problem
Mobile apps bundle your web assets. Environment variables from `.env` don't work.

### Solution: Build-time Environment Variables

**Option 1: Separate builds per environment**

```bash
# Build for production
SUPABASE_URL=https://prod.supabase.co npm run build
npx cap sync

# Build for staging
SUPABASE_URL=https://staging.supabase.co npm run build
npx cap sync
```

**Option 2: Config file**

Create `public/js/config.js`:
```javascript
// Mobile uses production by default
const config = {
  supabaseUrl: 'https://prod.supabase.co',
  supabaseAnonKey: 'your-prod-anon-key'
};

export default config;
```

**Option 3: Capacitor Config plugin**

Create custom config plugin to inject at build time.

---

## Part 8: Common Mobile-Specific Issues

### Issue: CORS Errors

**Problem:** Supabase blocks mobile app requests

**Solution:** Use HTTPS scheme in `capacitor.config.json`:
```json
{
  "server": {
    "androidScheme": "https",
    "iosScheme": "https"
  }
}
```

### Issue: Keyboard Covering Input

**Solution:** Install Keyboard plugin
```bash
npm install @capacitor/keyboard
```

```javascript
import { Keyboard } from '@capacitor/keyboard';

// Auto-scroll when keyboard opens
Keyboard.addListener('keyboardWillShow', info => {
  document.activeElement.scrollIntoView({ behavior: 'smooth', block: 'center' });
});
```

### Issue: Status Bar Styling

**Solution:** Install Status Bar plugin
```bash
npm install @capacitor/status-bar
```

```javascript
import { StatusBar, Style } from '@capacitor/status-bar';

// Light text on dark background
await StatusBar.setStyle({ style: Style.Dark });

// Dark text on light background
await StatusBar.setStyle({ style: Style.Light });
```

### Issue: App Doesn't Update After Changes

**Solution:** Force refresh
```bash
# Clear derived data (iOS)
rm -rf ~/Library/Developer/Xcode/DerivedData

# Clean build (Android)
cd android && ./gradlew clean

# Re-sync
npx cap sync
```

### Issue: Camera/Photo Permissions Not Working

**Solution:** Add usage descriptions to Info.plist (iOS) and permissions to AndroidManifest.xml (Android)

**Use Capacitor Camera plugin:**
```bash
npm install @capacitor/camera
```

```javascript
import { Camera, CameraResultType } from '@capacitor/camera';

const image = await Camera.getPhoto({
  quality: 90,
  allowEditing: false,
  resultType: CameraResultType.Uri
});
```

---

## Part 9: Testing Checklist

Before submitting to stores:

**Functionality:**
- [ ] All features work on mobile
- [ ] Authentication flows (signup, login, logout)
- [ ] Database CRUD operations
- [ ] File uploads (if applicable)
- [ ] Deep linking (if applicable)
- [ ] Push notifications (if applicable)

**UI/UX:**
- [ ] No text cutoff on small screens
- [ ] Touch targets ≥44x44 pixels
- [ ] Keyboard doesn't cover inputs
- [ ] Loading states visible
- [ ] Error messages clear

**Performance:**
- [ ] App loads in <3 seconds
- [ ] No lag on scrolling
- [ ] Images optimized

**Platform-Specific:**
- [ ] iOS: Safe area insets respected (notch)
- [ ] Android: Back button works correctly
- [ ] Status bar styled appropriately

**Security:**
- [ ] HTTPS only
- [ ] No secrets in client code
- [ ] Supabase RLS policies enforced

---

## Part 10: Resources

**Capacitor:**
- [Documentation](https://capacitorjs.com/docs)
- [Plugins](https://capacitorjs.com/docs/plugins)
- [Community Plugins](https://github.com/capacitor-community)

**iOS:**
- [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)

**Android:**
- [Google Play Console Help](https://support.google.com/googleplay/android-developer)
- [Material Design Guidelines](https://material.io/design)

**App Store Optimization:**
- [App Store Screenshots Guide](https://developer.apple.com/app-store/product-page/)
- [Google Play Asset Guidelines](https://support.google.com/googleplay/android-developer/answer/9866151)

---

## Questions?

For Capacitor issues, check:
- [Capacitor GitHub Issues](https://github.com/ionic-team/capacitor/issues)
- [Ionic Forum](https://forum.ionicframework.com/c/capacitor/)

For store submission issues:
- iOS: [Apple Developer Forums](https://developer.apple.com/forums/)
- Android: [Google Play Console Help](https://support.google.com/googleplay/android-developer/)
