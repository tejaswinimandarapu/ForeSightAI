# BigQuery Analytics Setup & Usage

## ✅ BigQuery Analytics is Now Correctly Configured!

BigQuery is set up to track analytics/metrics from your application. Here's what's being tracked:

## 📊 What Gets Tracked

### 1. File Upload Metrics (`/api/upload`)
- **Event Type**: `file_upload`
- **Data Tracked**:
  - File ID
  - Filename
  - File size
  - Number of chunks created
  - Timestamp

### 2. Analysis Metrics (`/api/analyze`)
- **Event Type**: `analysis`
- **Data Tracked**:
  - File ID
  - Analysis type (e.g., "full_analysis")
  - Timestamp

### 3. Prediction Metrics (`/api/predict`)
- **Event Type**: `prediction`
- **Data Tracked**:
  - File ID
  - Risk score (0-100)
  - Time to failure estimate
  - Confidence level
  - Timestamp

## 🗄️ BigQuery Schema

The table structure is automatically created:

| Field | Type | Description |
|-------|------|-------------|
| `timestamp` | TIMESTAMP | When the event occurred |
| `event_type` | STRING | Type of event (file_upload, analysis, prediction) |
| `file_id` | STRING | Unique file identifier |
| `metadata` | STRING (JSON) | Additional event-specific data |

## 🔧 Setup Instructions

### Step 1: Enable BigQuery in Google Cloud

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Navigate to **BigQuery**
3. The dataset and table will be **auto-created** when first used

### Step 2: Update `.env` File

```env
# BigQuery (for analytics)
BIGQUERY_DATASET=failure_metrics
BIGQUERY_TABLE=analyses
GOOGLE_CLOUD_PROJECT=your-project-id
```

### Step 3: Grant Permissions

Make sure your service account has BigQuery permissions:
- `roles/bigquery.dataEditor` - To write data
- `roles/bigquery.jobUser` - To create tables

## 📈 Querying Analytics

Once data is in BigQuery, you can query it:

### Example Queries

**Count uploads by day:**
```sql
SELECT 
  DATE(timestamp) as date,
  COUNT(*) as upload_count
FROM `your-project.failure_metrics.analyses`
WHERE event_type = 'file_upload'
GROUP BY date
ORDER BY date DESC
```

**Average risk scores:**
```sql
SELECT 
  AVG(CAST(JSON_EXTRACT_SCALAR(metadata, '$.risk_score') AS FLOAT64)) as avg_risk_score
FROM `your-project.failure_metrics.analyses`
WHERE event_type = 'prediction'
```

**Analysis frequency:**
```sql
SELECT 
  event_type,
  COUNT(*) as count
FROM `your-project.failure_metrics.analyses`
GROUP BY event_type
```

## ✅ Features

1. **Auto-Creation**: Dataset and table are created automatically
2. **Error Handling**: Fails silently if BigQuery is not configured
3. **Optional**: Works perfectly without BigQuery (just no analytics)
4. **Non-Blocking**: Analytics writes don't slow down API responses
5. **Structured Data**: All metrics stored in consistent format

## 🎯 Usage

BigQuery analytics are **automatically enabled** when:
- `GOOGLE_CLOUD_PROJECT` is set
- `BIGQUERY_DATASET` is set (non-empty)

**To disable**: Leave `BIGQUERY_DATASET` empty in `.env`

## 📊 What You Can Build

With this analytics data, you can:
- 📈 Track usage patterns
- 🔍 Analyze failure trends
- 📉 Monitor risk scores over time
- 📅 Create dashboards
- 🔔 Set up alerts
- 📊 Generate reports

## ✅ Verification

To verify BigQuery is working:

1. Make a request to `/api/upload`
2. Check BigQuery console: `failure_metrics.analyses` table
3. You should see a new row with `event_type = 'file_upload'`

## 🎉 Summary

✅ **BigQuery analytics is correctly configured**
✅ **Tracks all important events**
✅ **Auto-creates tables**
✅ **Fails gracefully if not configured**
✅ **Ready for production use**

Everything is set up correctly! 🚀

