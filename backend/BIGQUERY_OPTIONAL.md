# BigQuery - Is It Required?

## Short Answer: **NO, BigQuery is OPTIONAL** ✅

## What BigQuery Does

BigQuery is **only used for analytics and metrics tracking**:
- Tracks file uploads
- Logs analysis events
- Records prediction metrics

**It does NOT affect core functionality!**

## What Still Works Without BigQuery

✅ **All endpoints work perfectly without BigQuery:**
- `/api/upload` - File upload and parsing
- `/api/analyze` - Gemini AI analysis
- `/api/embed` - Embedding generation
- `/api/chat` - RAG-based Q&A
- `/api/predict` - Risk prediction

**The only thing you lose:** Analytics/metrics tracking in BigQuery

## How to Disable BigQuery

Simply leave the BigQuery fields **empty** in your `.env` file:

```env
# BigQuery (OPTIONAL - leave empty to disable)
BIGQUERY_DATASET=
BIGQUERY_TABLE=analyses
```

The code will automatically skip BigQuery operations if not configured.

## When Do You Need BigQuery?

You only need BigQuery if:
- ✅ You want to track analytics (file uploads, analyses, predictions)
- ✅ You want to build dashboards from metrics
- ✅ You need historical data analysis
- ✅ You're doing production monitoring

## Recommendation

**For development/testing:** Skip BigQuery (leave it empty)
**For production:** Set it up if you want analytics

## Setup (If You Want It)

1. Go to Google Cloud Console → BigQuery
2. Create dataset: `failure_metrics`
3. The table will be auto-created

**Add to `.env`:**
```env
BIGQUERY_DATASET=failure_metrics
BIGQUERY_TABLE=analyses
```

## Summary

- ✅ **BigQuery = Completely Optional**
- ✅ **Core functionality works without it**
- ✅ **Only used for analytics/metrics**
- ✅ **Leave empty to disable**

**You can safely ignore BigQuery and focus on the core features!**

