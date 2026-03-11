# Fix for numpy compatibility issue
# Run this script to fix the "numpy.dtype size changed" error

import subprocess
import sys

print("Fixing numpy compatibility issue...")
print("=" * 50)

# Uninstall conflicting packages
print("\n1. Uninstalling old packages...")
subprocess.run([sys.executable, "-m", "pip", "uninstall", "-y", "numpy", "pandas"])

# Reinstall with compatible versions
print("\n2. Installing compatible versions...")
subprocess.run([sys.executable, "-m", "pip", "install", "numpy==1.26.4"])
subprocess.run([sys.executable, "-m", "pip", "install", "pandas==2.0.3"])

print("\n" + "=" * 50)
print("✅ Fix complete! Now run: streamlit run app.py")
