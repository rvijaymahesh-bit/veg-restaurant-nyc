#!/usr/bin/env bash
# Start the backend (8101) and frontend (3100). Ctrl+C stops both.
set -e
cd "$(dirname "$0")/.."
(cd server && exec uv run uvicorn main:app --port 8101) &
API=$!
trap 'kill $API 2>/dev/null' EXIT
cd client
[ -d node_modules ] || npm install
npm run dev
