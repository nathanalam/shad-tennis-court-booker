#!/usr/bin/env python3
import requests
import argparse
import os
import sys
import json

def parse_arguments():
    """Parse command line arguments for the booking parameters."""
    parser = argparse.ArgumentParser(description='Book tennis courts at HBS')
    
    parser.add_argument('--month', '-m', type=int, required=True, 
                        help='Month of the booking (1-12)')
    parser.add_argument('--day', '-d', type=int, required=True, 
                        help='Day of the booking (1-31)')
    parser.add_argument('--year', '-y', type=int, required=True, 
                        help='Year of the booking (e.g., 2025)')
    parser.add_argument('--time', '-t', type=str, default='', 
                        help='Time of the booking (optional)')
    parser.add_argument('--value', '-v', type=int, default=0, 
                        help='Value parameter (default: 0)')
    
    # Fixed IDs from the original request
    parser.add_argument('--bid', type=str, 
                        default='6be4b049-3715-4514-9c21-f0cb25128432',
                        help='Building ID (default from original request)')
    parser.add_argument('--fid', type=str, 
                        default='199d4d8c-c87b-48e7-b3ff-8635229e92f6',
                        help='Facility ID (default from original request)')
    parser.add_argument('--aid', type=str, 
                        default='9eca9bde-9c78-4077-b6e6-04420d9784ae',
                        help='Activity ID (default from original request)')
    parser.add_argument('--tsid', type=str, 
                        default='5951d6f9-9948-4302-b915-40d712e58812',
                        help='Time Slot ID (default from original request)')
    parser.add_argument('--tsiid', type=str, 
                        default='8978282c-790d-42e1-ad98-1f90a52b4344',
                        help='Time Slot Instance ID (default from original request)')
    
    return parser.parse_args()

def get_cookies_from_env():
    """Get cookies from environment variable."""
    cookies_str = os.environ.get('HBS_COOKIES')
    if not cookies_str:
        print("Error: HBS_COOKIES environment variable not set.")
        print("Please set it with your browser cookies, for example:")
        print('export HBS_COOKIES="HBSAnalytics=value; ASP.NET_SessionId=value; ..."')
        sys.exit(1)
    
    # Convert cookie string to dictionary
    cookies_dict = {}
    for cookie in cookies_str.split(';'):
        if '=' in cookie:
            name, value = cookie.strip().split('=', 1)
            cookies_dict[name] = value
    
    return cookies_dict

def book_court(args, cookies):
    """Make the booking request with the provided parameters."""
    url = 'https://shad.hbs.edu/booking/reserve'
    
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'application/x-www-form-urlencoded',
    }
    
    data = {
        'bId': args.bid,
        'fId': args.fid,
        'aId': args.aid,
        'tsId': args.tsid,
        'tsiId': args.tsiid,
        'y': args.year,
        'm': args.month,
        'd': args.day,
        't': args.time,
        'v': args.value
    }
    
    try:
        response = requests.post(url, headers=headers, cookies=cookies, data=data)
        
        # Print response details
        print(f"Status Code: {response.status_code}")
        print("Response Headers:")
        for key, value in response.headers.items():
            print(f"  {key}: {value}")
        
        print("\nResponse Body:")
        json_response = None
        try:
            # Try to parse as JSON for prettier output
            json_response = response.json()
            print(json.dumps(json_response, indent=2))
        except:
            # If not JSON, print raw text
            print(response.text)
        
        # Check if the booking was actually successful
        booking_successful = False
        if response.status_code == 200 and json_response:
            if 'Success' in json_response and json_response['Success'] is True:
                print("\nSuccess! Court booking request completed successfully.")
                booking_successful = True
            else:
                print("\nWarning: Request completed but booking was not successful.")
                print("Reason: The server returned Success=false in the response.")
        else:
            print("\nWarning: Request completed but returned non-200 status code or invalid response.")
        
        return booking_successful
        
    except requests.exceptions.RequestException as e:
        print(f"Error making request: {e}")
        return False

def main():
    """Main function to run the script."""
    print("HBS Tennis Court Booking Tool")
    print("-----------------------------")
    
    # Parse command line arguments
    args = parse_arguments()
    
    # Get cookies from environment variable
    cookies = get_cookies_from_env()
    
    # Make the booking request
    success = book_court(args, cookies)
    
    if success:
        print("\nBooking process completed successfully!")
        print("Your court has been reserved.")
    else:
        print("\nBooking process completed, but the reservation was not successful.")
        print("Please check the response details above for more information.")
        print("Common reasons for failure:")
        print("  - The court may already be booked")
        print("  - Your session may have expired (try refreshing cookies)")
        print("  - The booking window may not be open yet")
        sys.exit(1)

if __name__ == "__main__":
    main()