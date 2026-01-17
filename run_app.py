import sys
import os

# Suppress TensorFlow warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

try:
    print("Starting Face Recognition Attendance System...")
    print("=" * 60)
    
    # Import and run the main application
    with open('attendance.py', 'r', encoding='utf-8') as f:
        code = f.read()
    
    exec(code)
    
except Exception as e:
    print("\n" + "=" * 60)
    print("ERROR DETAILS:")
    print("=" * 60)
    print(f"Error Type: {type(e).__name__}")
    print(f"Error Message: {str(e)}")
    print("\nFull Traceback:")
    import traceback
    traceback.print_exc()
    print("=" * 60)
    input("\nPress Enter to exit...")
    sys.exit(1)
