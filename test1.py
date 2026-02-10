# ==============================
# VS Code Python Setup Test
# ==============================

# Import required modules
import sys
import platform


# Function to test Python setup
def test_setup():

    # Title
    print("----- VS Code Mac Test Report -----")

    # Show Python version
    print(f"Python Version: {sys.version}")

    # Show Operating System details
    print(f"Operating System: {platform.system()} {platform.release()}")

    # ------------------------------
    # Simple calculation test
    # ------------------------------
    numbers = [1, 2, 3, 4, 5]
    total = sum(numbers)

    print(f"Calculation Test: The sum of {numbers} is {total}")

    # Check if calculation is correct
    if total == 15:
        print("✅ VS Code is running Python correctly!")
    else:
        print("❌ Something went wrong with the calculation.")


# Main block (best practice in Python)
if __name__ == "__main__":
    test_setup()
