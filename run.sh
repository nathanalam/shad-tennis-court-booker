#!/bin/bash

# Tennis Court Booking Script
# Runs the booking script every 10 seconds and logs output
# Usage: ./run.sh
# Stop with Ctrl+C

echo "Starting tennis court booking script at $(date)" > booking_log.txt
echo "Running 'uv run tennis_court_booker.py -m 10 -d 20 -y 2025' every 10 seconds" >> booking_log.txt
echo "----------------------------------------" >> booking_log.txt

while true; do
    echo "Attempt at $(date)" >> booking_log.txt
    uv run tennis_court_booker.py -m 10 -d 20 -y 2025 >> booking_log.txt 2>&1
    echo "----------------------------------------" >> booking_log.txt
    sleep 10
done