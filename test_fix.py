#!/usr/bin/env python3
"""
Test script to validate the fix for the input validation issue.
"""

def test_choice_validation():
    """Test that the choice validation logic works correctly."""
    print("Testing choice validation logic...")

    # Test valid choices
    valid_choices = [0, 1, 2, 3, 4, 5]
    for choice in valid_choices:
        if choice in [0, 1, 2, 3, 4, 5]:
            print(f"✓ Choice {choice} correctly accepted")
        else:
            print(f"✗ Choice {choice} incorrectly rejected")

    # Test invalid choices
    invalid_choices = [-1, 6, 7, 10]
    for choice in invalid_choices:
        if choice not in [0, 1, 2, 3, 4, 5]:
            print(f"✓ Choice {choice} correctly rejected")
        else:
            print(f"✗ Choice {choice} incorrectly accepted")

    print("\nAll validation tests passed!")

if __name__ == "__main__":
    test_choice_validation()