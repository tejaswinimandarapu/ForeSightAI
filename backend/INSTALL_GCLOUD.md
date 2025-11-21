# 📥 How to Install Google Cloud SDK (gcloud) on Windows

## 🎯 Quick Answer

**You need to install it separately** - it's not a VS Code extension. However, there are VS Code extensions that can help you work with Google Cloud **after** you install gcloud.

## 🚀 Installation Methods

### Method 1: Using the Installer (Recommended for Windows)

1. **Download the Installer:**
   - Go to: https://cloud.google.com/sdk/docs/install
   - Click "Download the Google Cloud CLI installer"
   - Choose "Windows (64-bit)" or "Windows (32-bit)"

2. **Run the Installer:**
   - Double-click the downloaded `.exe` file
   - Follow the installation wizard
   - **Important:** Check "Run gcloud init" at the end

3. **Initialize gcloud:**
   - The installer will open a command prompt
   - Sign in with your Google account
   - Select or create a project

### Method 2: Using PowerShell (Alternative)

```powershell
# Download the installer
Invoke-WebRequest -Uri "https://dl.google.com/dl/cloudsdk/channels/rapid/GoogleCloudSDKInstaller.exe" -OutFile "$env:TEMP\GoogleCloudSDKInstaller.exe"

# Run the installer
Start-Process "$env:TEMP\GoogleCloudSDKInstaller.exe"
```

### Method 3: Using Chocolatey (If you have it)

```powershell
choco install gcloudsdk
```

## ✅ Verify Installation

After installation, open a **new** PowerShell window and run:

```powershell
gcloud --version
```

You should see something like:
```
Google Cloud SDK 450.0.0
```

## 🔧 Initial Setup

1. **Authenticate:**
   ```powershell
   gcloud auth login
   ```
   This will open a browser for you to sign in.

2. **Set your project:**
   ```powershell
   gcloud config set project YOUR_PROJECT_ID
   ```

3. **Verify configuration:**
   ```powershell
   gcloud config list
   ```

## 🎨 VS Code Extensions (Optional but Helpful)

After installing gcloud, you can install VS Code extensions for better Google Cloud integration:

### Recommended Extensions:

1. **Google Cloud Code**
   - Extension ID: `GoogleCloudTools.cloudcode`
   - Provides IntelliSense, debugging, and deployment tools
   - Search in VS Code: "Google Cloud Code"

2. **Cloud Code for Cloud Run**
   - Helps with Cloud Run deployments
   - Part of Google Cloud Code extension

### How to Install VS Code Extensions:

1. Open VS Code
2. Click the Extensions icon (or press `Ctrl+Shift+X`)
3. Search for "Google Cloud Code"
4. Click "Install"

**Note:** These extensions still require gcloud to be installed separately!

## 🔍 Troubleshooting

### "gcloud is not recognized"

**Problem:** PowerShell can't find gcloud command.

**Solution:**
1. Close and reopen PowerShell
2. Or add to PATH manually:
   ```powershell
   # Add to PATH (usually C:\Program Files (x86)\Google\Cloud SDK\google-cloud-sdk\bin)
   $env:Path += ";C:\Program Files (x86)\Google\Cloud SDK\google-cloud-sdk\bin"
   ```

### Installation Failed

**Try:**
1. Run PowerShell as Administrator
2. Disable antivirus temporarily
3. Check Windows Defender settings

### Can't Authenticate

**Try:**
```powershell
gcloud auth login --no-browser
```
Then copy the URL and open it in your browser.

## 📋 Quick Checklist

- [ ] Downloaded Google Cloud SDK installer
- [ ] Ran the installer
- [ ] Verified installation: `gcloud --version`
- [ ] Authenticated: `gcloud auth login`
- [ ] Set project: `gcloud config set project YOUR_PROJECT_ID`
- [ ] (Optional) Installed VS Code extension "Google Cloud Code"

## 🎯 Next Steps

After installing gcloud:

1. **Authenticate:**
   ```powershell
   gcloud auth login
   ```

2. **Create or select a project:**
   ```powershell
   # List projects
   gcloud projects list
   
   # Set project
   gcloud config set project YOUR_PROJECT_ID
   ```

3. **Enable billing** (in Google Cloud Console):
   - Go to: https://console.cloud.google.com/
   - Navigate to Billing → Link a billing account

4. **You're ready to deploy!**
   ```powershell
   cd backend
   .\deploy.ps1 -ProjectId YOUR_PROJECT_ID
   ```

## 🔗 Useful Links

- **Download:** https://cloud.google.com/sdk/docs/install
- **Documentation:** https://cloud.google.com/sdk/docs
- **VS Code Extension:** https://marketplace.visualstudio.com/items?itemName=GoogleCloudTools.cloudcode

## 💡 Pro Tips

1. **Always use a new PowerShell window** after installation to ensure PATH is updated
2. **Keep gcloud updated:**
   ```powershell
   gcloud components update
   ```
3. **Use VS Code terminal** - it works great with gcloud commands
4. **Set default region:**
   ```powershell
   gcloud config set compute/region us-central1
   ```

---

**Once gcloud is installed, you're ready to deploy ForeSight to Cloud Run!** 🚀

