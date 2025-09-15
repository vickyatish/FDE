#!/usr/bin/env python3
"""Demo script for the package dispatcher."""

from robot_sorter.dispatcher import sort

def main():
    print("🤖 Thoughtful Robotics Package Dispatcher Demo")
    print("=" * 50)
    
    # Test cases
    test_cases = [
        (10, 10, 10, 1, "STANDARD - small package"),
        (100, 100, 100, 19.9, "SPECIAL - bulky by volume"),
        (150, 1, 1, 25, "REJECTED - both bulky and heavy"),
        (100, 100, 99, 19.9, "STANDARD - just under thresholds"),
        (149, 149, 149, 19.9, "SPECIAL - bulky by volume"),
        (10, 10, 10, 20, "SPECIAL - heavy"),
        (0, 0, 0, 0, "STANDARD - zero dimensions"),
    ]
    
    for width, height, length, mass, description in test_cases:
        result = sort(width, height, length, mass)
        volume = width * height * length
        print(f"📦 sort({width:3}, {height:3}, {length:3}, {mass:4}) = {result:8} | {description}")
        print(f"    Volume: {volume:,} cm³, Max dim: {max(width, height, length)} cm, Mass: {mass} kg")
        print()

if __name__ == "__main__":
    main()
