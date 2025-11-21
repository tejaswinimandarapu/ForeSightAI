# Pinecone Quick Start Guide

## 🚀 5-Minute Setup

### 1. Sign Up (Free)
- Go to: https://www.pinecone.io/
- Click **"Get Started"** or **"Sign Up"**
- Use email, Google, or GitHub to sign up
- **Free tier includes**: 100K vectors, 1M queries/month

### 2. Get Your API Key
1. After login, you'll see the dashboard
2. Click **"API Keys"** in the left menu
3. You'll see a default API key - **click to copy it**
   - Format: `xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`

### 3. Create an Index
1. Click **"Indexes"** in the left menu
2. Click **"Create Index"** button
3. Fill in:
   ```
   Name: failure-logs
   Dimensions: 384
   Metric: cosine
   Cloud: AWS (or GCP)
   Region: us-east-1 (or closest to you)
   ```
4. Click **"Create"**
5. Wait ~1 minute for it to be ready

### 4. Update Your `.env` File

Open `backend/.env` and update lines 12-15:

```env
# Pinecone
PINECONE_API_KEY=paste-your-api-key-here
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

### 5. Test It

Run your backend:
```bash
cd backend
uvicorn main:app --reload
```

The index will be auto-created if it doesn't exist!

## 📋 What You Need

| Item | Where to Find | Example Value |
|------|---------------|---------------|
| **API Key** | Dashboard → API Keys | `abc12345-6789-...` |
| **Index Name** | Dashboard → Indexes → Your Index | `failure-logs` |
| **Environment** | Dashboard → Indexes → Region | `us-east-1` |

## ✅ That's It!

Once you've added these to your `.env` file:
- ✅ `/api/embed` will store embeddings
- ✅ `/api/chat` will use RAG for smart Q&A
- ✅ Vector search will work automatically

## 🆘 Troubleshooting

**"API Key invalid"**
- Make sure you copied the entire key (no spaces)
- Check it's from the correct project

**"Index not found"**
- Make sure index name matches exactly
- Wait 1-2 minutes after creating

**"Environment error"**
- For serverless, you can use just the region: `us-east-1`
- The code handles this automatically

## 🎯 Next Steps

1. ✅ Get API key from Pinecone dashboard
2. ✅ Create index named `failure-logs`
3. ✅ Add to `.env` file
4. ✅ Start your backend - it will work!

Need more help? See `PINECONE_SETUP.md` for detailed instructions.

