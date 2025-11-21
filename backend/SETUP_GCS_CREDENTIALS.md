# How to Set Up Google Cloud Storage Credentials (Windows)

## 🎯 Quick Answer

**You don't need to run that command in PowerShell!** Instead, add the path to your `.env` file.

## 📝 Step-by-Step Guide

### Option 1: Use Service Account Key File (Recommended)

#### Step 1: Create a Service Account

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Select your project
3. Navigate to **IAM & Admin** → **Service Accounts**
4. Click **"Create Service Account"**
5. Fill in:
   - **Name**: `ai-copilot-storage`
   - **Description**: `Service account for file uploads`
6. Click **"Create and Continue"**

#### Step 2: Grant Permissions

1. In the **"Grant this service account access to project"** section:
   - Select role: **"Storage Object Creator"** (or **"Storage Admin"** for full access)
2. Click **"Continue"** → **"Done"**

#### Step 3: Create and Download Key

1. Click on the service account you just created
2. Go to **"Keys"** tab
3. Click **"Add Key"** → **"Create new key"**
4. Select **JSON** format
5. Click **"Create"** - This will download a JSON file

#### Step 4: Save the Key File

1. **Save the downloaded JSON file** to a safe location, for example:
   ```
   C:\Users\tejas\OneDrive\Desktop\project 1\backend\gcs-credentials.json
   ```
   Or anywhere you prefer, just remember the path!

#### Step 5: Add to .env File

1. Open `backend\.env` file (create it from `env.example` if it doesn't exist)
2. Add this line with the **actual path** to your JSON file:

```env
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\tejas\OneDrive\Desktop\project 1\backend\gcs-credentials.json
```

**Important Notes:**
- Use **forward slashes** `/` or **double backslashes** `\\` in Windows paths
- Or use the full path with backslashes: `C:\\Users\\tejas\\...`
- Make sure the path is correct!

### Option 2: Use Application Default Credentials (Easier for Local Development)

If you have `gcloud` CLI installed:

```powershell
# Install gcloud if you don't have it
# Download from: https://cloud.google.com/sdk/docs/install

# Authenticate
gcloud auth login

# Set up Application Default Credentials
gcloud auth application-default login
```

**Then you can leave `GOOGLE_APPLICATION_CREDENTIALS` empty or commented out in `.env`:**

```env
# GOOGLE_APPLICATION_CREDENTIALS=  # Leave empty if using ADC
```

## ✅ Your .env File Should Look Like This

```env
# Google Cloud (REQUIRED)
GOOGLE_CLOUD_PROJECT=your-project-id
GCS_BUCKET_NAME=ai-failure-copilot-uploads

# Option 1: Service Account Key File (recommended)
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\tejas\OneDrive\Desktop\project 1\backend\gcs-credentials.json

# Option 2: Leave empty if using gcloud auth application-default login
# GOOGLE_APPLICATION_CREDENTIALS=

# Gemini API (REQUIRED)
GEMINI_API_KEY=your-gemini-api-key

# ... rest of your config
```

## 🔍 Verify Your Setup

After setting up, test it by running your backend:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

If you see errors about credentials, double-check:
1. ✅ The path in `.env` is correct
2. ✅ The JSON file exists at that path
3. ✅ The service account has Storage permissions
4. ✅ The bucket name matches in `GCS_BUCKET_NAME`

## 🚨 Common Issues

### Issue: "Service account key file not found"
**Solution:** Check the path in `.env` - use absolute path with proper escaping

### Issue: "Permission denied"
**Solution:** Make sure the service account has "Storage Object Creator" role

### Issue: "Bucket not found"
**Solution:** 
1. Create the bucket in Google Cloud Console
2. Make sure `GCS_BUCKET_NAME` matches exactly

## 📚 Additional Resources

- [Google Cloud Authentication Guide](https://cloud.google.com/docs/authentication/external/set-up-adc)
- [Service Account Best Practices](https://cloud.google.com/iam/docs/best-practices-service-accounts)

