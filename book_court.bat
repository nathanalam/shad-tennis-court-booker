@echo off
echo Tennis Court Booking - %DATE% %TIME% >> booking_log.txt
echo ---------------------------------------- >> booking_log.txt

REM Set the HBS_COOKIES environment variable
REM set HBS_COOKIES=your_cookies_here

REM Run the booking script with the desired parameters
uv run "%~dp0tennis_court_booker.py" --year 2025 --month 10 --day 20 >> booking_log.txt 2>&1

echo. >> booking_log.txt
echo Booking attempt completed - %DATE% %TIME% >> booking_log.txt
echo ======================================== >> booking_log.txt
echo. >> booking_log.txt