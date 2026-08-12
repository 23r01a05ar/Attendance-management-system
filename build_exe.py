import subprocess
import os
import sys
import os

if __name__ == "__main__":
    print("Building Executable...")
    try:
        subprocess.run([
            sys.executable,
            "-m",
            "PyInstaller",
            "-y",
            "AttendanceManager.spec"
        ], check=True)
        print("Build completed successfully. Check the 'dist' folder.")
    except subprocess.CalledProcessError as e:
        print(f"Error during build: {e}")
