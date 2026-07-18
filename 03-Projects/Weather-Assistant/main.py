import sys
import time
import os
from weather import WeatherService

class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def format_row(left_text: str, right_text: str = "") -> str:
    """Formats a single row to fit exactly within the CLI frame boundaries."""
    total_inner_width = 39  # Total width inside the borders '| ' and ' |'
    
    if not right_text:
        # Single left-aligned block
        return f"| {left_text.ljust(total_inner_width)} |"
    
    # Left key + Right value block
    combined = f"{left_text}{right_text}"
    return f"| {combined.ljust(total_inner_width)} |"

def draw_weather_card(city: str, temp: int, desc: str, humidity: int, wind: int):
    """Draws the ASCII weather card exactly as structured in target goals."""
    border = "+" + "-" * 41 + "+"
    header_text = "Weather Assistant v1.0"
    
    # Calculate spacing to center the header exactly
    inner_width = 41
    padding_left = (inner_width - len(header_text)) // 2
    padding_right = inner_width - len(header_text) - padding_left
    header_row = f"|{' ' * padding_left}{header_text}{' ' * padding_right}|"

    print(Colors.BLUE + border + Colors.ENDC)
    print(Colors.BLUE + header_row + Colors.ENDC)
    print(Colors.BLUE + border + Colors.ENDC)
    print(format_row(f"Enter City: {city}"))
    print(format_row(""))
    print(format_row("Temperature : ", f"{temp}°C"))
    print(format_row("Weather     : ", f"{desc}"))
    print(format_row("Humidity    : ", f"{humidity}%"))
    print(format_row("Wind Speed  : ", f"{wind} km/h"))
    print(Colors.BLUE + border + Colors.ENDC)

def main():
    service = WeatherService()
    
    clear_screen()
    print(f"{Colors.HEADER}{Colors.BOLD}=== Weather Assistant CLI Tool ==={Colors.ENDC}")
    
    try:
        city = input("Enter City Name (e.g., Ahmedabad): ").strip()
        if not city:
            print(f"{Colors.FAIL}Error: City name cannot be empty.{Colors.ENDC}")
            sys.exit(1)
            
        print(f"\n{Colors.BLUE}Fetching live weather data for '{city}'...{Colors.ENDC}")
        
        # Simple spinner delay for realism
        for char in ["/", "-", "\\", "|"]:
            sys.stdout.write(f"\rRetrieving details {char}")
            sys.stdout.flush()
            time.sleep(0.2)
        sys.stdout.write("\r")
        sys.stdout.flush()
        
        weather_data = service.fetch_weather(city)
        
        clear_screen()
        # Draw final card
        draw_weather_card(
            city=city.title(),
            temp=weather_data["temperature"],
            desc=weather_data["weather"],
            humidity=weather_data["humidity"],
            wind=weather_data["wind_speed"]
        )
        
    except KeyboardInterrupt:
        print(f"\n{Colors.WARNING}Process cancelled by user.{Colors.ENDC}")
    except Exception as e:
        print(f"\n{Colors.FAIL}Error: {e}{Colors.ENDC}")

if __name__ == "__main__":
    main()
