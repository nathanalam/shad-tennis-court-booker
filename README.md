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