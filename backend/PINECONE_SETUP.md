# Pinecone Setup Guide

## Step-by-Step Instructions

### Step 1: Create Pinecone Account

1. Go to [https://www.pinecone.io/](https://www.pinecone.io/)
2. Click **"Sign Up"** or **"Get Started"**
3. Sign up with:
   - Email address, OR
   - Google account, OR
   - GitHub account

### Step 2: Create a Project

1. After logging in, you'll see the Pinecone dashboard
2. Click **"Create Project"** or select an existing project
3. Give it a name (e.g., "ForeSight")
4. Click **"Create"**

### Step 3: Get Your API Key

1. In the Pinecone dashboard, look for **"API Keys"** in the left sidebar
2. Click on **"API Keys"**
3. You'll see your default API key (or click **"Create API Key"**)
4. **Copy the API key** - you'll need this for your `.env` file
   - It looks like: `xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`

### Step 4: Create an Index (Vector Database)

1. In the dashboard, click **"Indexes"** in the left sidebar
2. Click **"Create Index"**
3. Fill in the details:
   - **Index Name**: `failure-logs` (or any name you prefer)
   - **Dimensions**: `384` (this matches our embedding size)
   - **Metric**: `cosine` (for similarity search)
   - **Cloud Provider**: Choose `AWS` or `GCP` (your choice)
   - **Region**: Choose closest to you (e.g., `us-east-1`)
4. Click **"Create Index"**
5. Wait for the index to be created (usually takes 1-2 minutes)

### Step 5: Get Your Environment/Region

**Note**: Pinecone now uses serverless indexes, so you don't need the "environment" field anymore. However, if you're using the older pod-based indexes, you'll need it.

For **Serverless** (recommended):
- You only need the **API Key** and **Index Name**
- No environment needed

For **Pod-based** (older):
- The environment is usually shown in the index details
- Format: `us-east1-gcp` or `us-east-1-aws`

### Step 6: Update Your `.env` File

Open your `.env` file in the `backend` folder and update these lines:

```env
# Pinecone
PINECONE_API_KEY=your-actual-api-key-here
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1
```

**Example:**
```env
# Pinecone
PINECONE_API_KEY=abc12345-6789-0123-4567-890abcdef123
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1
```

### Step 7: Test the Setup

You can test if Pinecone is working by running:

```python
from pinecone import Pinecone

pc = Pinecone(api_key="your-api-key")
index = pc.Index("failure-logs")
print("Pinecone connected successfully!")
```

## Quick Reference

| Field | Where to Find It | Example |
|------|------------------|---------|
| `PINECONE_API_KEY` | Dashboard → API Keys | `abc12345-6789-0123...` |
| `PINECONE_INDEX_NAME` | Dashboard → Indexes → Your Index Name | `failure-logs` |
| `PINECONE_ENVIRONMENT` | Dashboard → Indexes → Index Details → Region | `us-east-1` |

## Free Tier Limits

Pinecone offers a **free tier** with:
- ✅ 1 index
- ✅ 100K vectors
- ✅ 1M queries/month
- ✅ Perfect for development and testing

## Troubleshooting

### "API Key not found"
- Make sure you copied the entire API key
- Check for extra spaces in your `.env` file

### "Index not found"
- Make sure the index name matches exactly (case-sensitive)
- Wait a few minutes after creating the index

### "Environment error"
- For serverless indexes, you can leave `PINECONE_ENVIRONMENT` empty or use the region name
- The code will handle it automatically

## Next Steps

After setting up Pinecone:
1. ✅ Your `/api/embed` endpoint will store embeddings
2. ✅ Your `/api/chat` endpoint will use RAG for Q&A
3. ✅ Vector search will work automatically

## Need Help?

- Pinecone Docs: https://docs.pinecone.io/
- Pinecone Console: https://app.pinecone.io/

