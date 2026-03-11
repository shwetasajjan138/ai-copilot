"""
Logo Generator Script
Run this to create a basic logo.png for the AI Co-Pilot dashboard
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os
    
    # Create a 200x200 image with blue gradient background
    img = Image.new('RGB', (200, 200), color='#1e3c72')
    draw = ImageDraw.Draw(img)
    
    # Draw a circle (steering wheel concept)
    draw.ellipse([40, 40, 160, 160], fill='#2a5298', outline='white', width=5)
    draw.ellipse([70, 70, 130, 130], fill='#1e3c72', outline='white', width=3)
    
    # Draw cross in center (steering wheel spokes)
    draw.line([100, 70, 100, 130], fill='white', width=4)
    draw.line([70, 100, 130, 100], fill='white', width=4)
    
    # Save the logo
    img.save('logo.png')
    print("✅ Logo created successfully: logo.png")
    print("You can replace this with your custom logo!")
    
except ImportError:
    print("⚠️ PIL/Pillow not installed. Install with: pip install Pillow")
    print("Or manually add your logo.png file to the project directory")
except Exception as e:
    print(f"❌ Error creating logo: {e}")
    print("Manually add your logo.png file to the project directory")
