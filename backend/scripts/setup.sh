#!/usr/bin/env bash
# Run this once after cloning to set up local config files.
set -e

echo "Setting up MediBot local config…"

if [ ! -f backend/.env ]; then
    cp backend/.env.example backend/.env
    echo "  ✓ Created backend/.env — add your ANTHROPIC_API_KEY"
else
    echo "  · backend/.env already exists — skipping"
fi

echo ""
echo "Next steps:"
echo "  1. Edit backend/.env and set ANTHROPIC_API_KEY"
echo "  2. Place PDFs in backend/data/documents/<collection>/"
echo "  3. Place mediassist.db in backend/data/db/"
echo "  4. docker-compose up --build"
echo "  5. docker exec medibot_backend python -m src.ingestion.ingest_documents"
echo "  6. Open http://localhost:3000"
