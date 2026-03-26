# onii-video-analytics-worker

Python worker service for video processing jobs consumed from SQS and persisted to DynamoDB/S3.

## Responsibilities

- Poll ingest and stage2 queues
- Download video objects from S3
- Run initial and advanced inference passes
- Persist detection results to DynamoDB
- Escalate low-confidence jobs from ingest to stage2 queue

## Environment Variables

- `INGEST_QUEUE_URL` (required)
- `STAGE2_QUEUE_URL` (required)
- `RESULTS_TABLE_NAME` (required)
- `AWS_REGION` (optional)
- `CONFIDENCE_THRESHOLD` (optional, default: `0.60`)
- `WORK_DIR` (optional, default: `/tmp/onii-worker`)
- `MODEL_STAGE1` (optional, default: `yolov8n.pt`)
- `MODEL_STAGE2` (optional, default: `yolov8m.pt`)

## Local Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
python -m worker.main
```

## Notes

- This starter uses placeholder frame extraction logic and minimal post-processing.
- Add your business rules for product/person reconciliation in `worker/inference.py`.
