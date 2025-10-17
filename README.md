# HBS Tennis Court Booking Tool

This Python script automates the process of booking tennis courts at Harvard Business School.

## Requirements

- Python 3.6 or higher
- `requests` library

## Installation

### Option 1: Quick Setup (Recommended)

The easiest way to set up the project is to use a virtual environment:

```bash
# Using uv (as seen in your commands)
uv venv
source .venv/bin/activate  # On Unix/macOS
.venv\Scripts\activate     # On Windows

# Install dependencies
uv pip install -e .
```

### Option 2: Manual Installation

If you prefer to install dependencies manually:

```bash
# Using pip
pip install requests

# Using uv
uv pip install requests
```

### Making Scripts Executable (Unix/macOS only)

```bash
chmod +x tennis_court_booker.py
```

## Setting Up Cookies

The script requires cookies from an authenticated HBS session.

### Manual Cookie Setup

If you prefer to set up cookies manually:

1. Log in to the HBS booking system in your browser
2. Extract your cookies (using browser developer tools)
3. Set them as an environment variable:

```bash
# On Windows (Command Prompt)
set HBS_COOKIES="HBSAnalytics=value; ASP.NET_SessionId=value; ..."

# On Windows (PowerShell)
$env:HBS_COOKIES="HBSAnalytics=value; ASP.NET_SessionId=value; ..."

# On macOS/Linux
export HBS_COOKIES="HBSAnalytics=value; ASP.NET_SessionId=value; ..."
```

### Extracting Cookies from Chrome (Quick Guide)

1. Open Chrome and navigate to https://shad.hbs.edu/booking/
2. Log in if you haven't already
3. Press F12 to open Developer Tools
4. Go to the "Application" tab
5. In the left sidebar, expand "Cookies" and click on "https://shad.hbs.edu"
6. You'll see a list of cookies
7. Right-click on the table header and select "Copy" > "Copy all as cURL (bash)"
8. Paste the curl command into a text editor
9. Copy the portion after the -b, set it as the env variable HBS_COOKIES

## Usage

Basic usage with required parameters:

```bash
python tennis_court_booker.py --year 2025 --month 10 --day 18
```

Full usage with all parameters:

```bash
python tennis_court_booker.py --year 2025 --month 10 --day 18 --time "14:00" --value 1
```

### Command Line Arguments

- `--year`, `-y`: Year of the booking (e.g., 2025)
- `--month`, `-m`: Month of the booking (1-12)
- `--day`, `-d`: Day of the booking (1-31)
- `--time`, `-t`: Time of the booking (optional)
- `--value`, `-v`: Value parameter (default: 0)

Advanced parameters (usually you don't need to change these):
- `--bid`: Building ID
- `--fid`: Facility ID
- `--aid`: Activity ID
- `--tsid`: Time Slot ID
- `--tsiid`: Time Slot Instance ID

## Example

To book a tennis court on October 18, 2025:

```bash
# Set your cookies first
export HBS_COOKIES="your_cookies_here"

# Make the booking
python tennis_court_booker.py --year 2025 --month 10 --day 18
```

## Automating with Windows Task Scheduler

For automated booking as soon as courts open up, Windows Task Scheduler is the recommended approach. This allows you to schedule the script to run at specific times or intervals without needing to keep a script running continuously.

### Using the Provided Batch Script Templates

This repository includes two batch script templates that you can use as a starting point:

1. **book_court.bat** - A simple script that makes a single booking attempt

To use these templates:

1. Edit the script to set your HBS_COOKIES value
2. Update the date parameters (year, month, day) as needed
3. Adjust any other parameters like time or value if needed

Example of the simple template (`book_court.bat`):

```batch
@echo off
echo Tennis Court Booking - %DATE% %TIME% >> booking_log.txt
echo ---------------------------------------- >> booking_log.txt

REM Set the HBS_COOKIES environment variable
set HBS_COOKIES=your_cookies_here

REM Run the booking script with the desired parameters
python "%~dp0tennis_court_booker.py" --year 2025 --month 10 --day 18 >> booking_log.txt 2>&1

echo. >> booking_log.txt
echo Booking attempt completed - %DATE% %TIME% >> booking_log.txt
echo ======================================== >> booking_log.txt
echo. >> booking_log.txt
```

Replace `your_cookies_here` with your actual cookies and update the date parameters as needed.

### Setting Up Windows Task Scheduler

1. Open Task Scheduler (search for "Task Scheduler" in the Start menu)
2. Click "Create Basic Task" in the right panel
3. Enter a name (e.g., "Tennis Court Booking") and description, then click "Next"
4. Select when you want the task to start (e.g., "Daily"), then click "Next"
5. Set the start time and recurrence pattern, then click "Next"
6. Select "Start a program" and click "Next"
7. Browse to select your `book_court.bat` file, then click "Next"
8. Review your settings and click "Finish"

### Advanced Task Settings

For more control over your scheduled task:

1. After creating the basic task, find it in the Task Scheduler library
2. Right-click on it and select "Properties"
3. In the "General" tab, check "Run with highest privileges"
4. In the "Triggers" tab, you can edit the existing trigger or add new ones:
   - Click "Edit" or "New" to modify when the task runs
   - Check "Repeat task every:" and set it to your desired interval (e.g., 5 minutes)
   - Set "for a duration of:" to how long you want it to keep trying (e.g., 1 hour)
5. In the "Actions" tab, you can edit the action to ensure the working directory is set correctly
6. In the "Conditions" tab, uncheck "Start the task only if the computer is on AC power"
7. In the "Settings" tab, configure additional options as needed
8. Click "OK" to save your changes

### Setting Environment Variables for the Task

There are two ways to set the HBS_COOKIES environment variable for your scheduled task:

1. **In the batch file** (as shown above):
   ```batch
   set HBS_COOKIES=your_cookies_here
   ```

2. **In the Task Scheduler**:
   - Open the task properties
   - Go to the "Actions" tab and edit the action
   - In the "Add arguments" field, add: `/c "set HBS_COOKIES=your_cookies_here && python tennis_court_booker.py --year 2025 --month 10 --day 18"`

### Viewing Logs

The batch script above logs all output to a file named `booking_log.txt` in the same directory as the batch file. To view the logs:

1. Open the directory containing your batch file
2. Open `booking_log.txt` in any text editor
3. The log will contain the output from each booking attempt, including success or failure messages

You can also modify the batch script to use a different log file location if desired:

```batch
REM Log to a specific location
python "%~dp0tennis_court_booker.py" --year 2025 --month 10 --day 18 >> "C:\Logs\booking_log.txt" 2>&1
```

### Multiple Booking Attempts

To make multiple booking attempts in a single scheduled run, you can modify the batch script:

```batch
@echo off
echo Tennis Court Booking - %DATE% %TIME% >> booking_log.txt
echo ---------------------------------------- >> booking_log.txt

REM Set the HBS_COOKIES environment variable
set HBS_COOKIES=your_cookies_here

REM Try booking multiple times with a delay between attempts
for /L %%i in (1,1,10) do (
    echo Attempt %%i of 10 - %TIME% >> booking_log.txt
    python "%~dp0tennis_court_booker.py" --year 2025 --month 10 --day 18 >> booking_log.txt 2>&1
    
    REM Wait 30 seconds between attempts
    timeout /t 30 /nobreak > nul
)

echo. >> booking_log.txt
echo Booking attempts completed - %DATE% %TIME% >> booking_log.txt
echo ======================================== >> booking_log.txt
echo. >> booking_log.txt
```

This script will make 10 attempts with a 30-second delay between each attempt.

## Success Detection

The booking script properly checks for actual booking success by examining the JSON response from the server, not just the HTTP status code. This ensures that you get accurate feedback about whether your booking was actually successful.

When a booking attempt fails, the script will provide detailed information about why it might have failed, such as:
- The court may already be booked
- Your session may have expired (try refreshing cookies)
- The booking window may not be open yet

This is particularly important when using the batch scripts with multiple attempts, as they will continue trying until they receive a true success confirmation from the server.

## Troubleshooting

### ModuleNotFoundError: No module named 'requests'

If you see this error, it means the required dependencies are not installed. Fix it by:

```bash
# Using the recommended virtual environment approach
uv venv
source .venv/bin/activate  # On Unix/macOS
.venv\Scripts\activate     # On Windows
uv pip install -e .

# Or install just the requests library
uv pip install requests
```

### Running the Scripts

Make sure to run the scripts from within the project directory:

```bash
# Navigate to the project directory
cd tennis_court_booker

# Run the main booking script
python tennis_court_booker.py --year 2025 --month 10 --day 20


# Or the batch script
book_court.bat
```

### Cookie Issues

If your bookings consistently fail with Success=false:
1. Your cookies may have expired - run the extract_cookies.py script again to update them
2. Make sure you're logged into the HBS booking system in your browser before extracting cookies
3. Check that the HBS_COOKIES environment variable is correctly set