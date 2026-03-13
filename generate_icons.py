"""
Generate PWA App Icons
Run this script to create placeholder icons for the PWA
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Create icons directory
icons_dir = 'static/icons'
os.makedirs(icons_dir, exist_ok=True)

# Icon sizes
sizes = [72, 96, 128, 144, 152, 192, 384, 512]

# Colors
bg_color = (79, 70, 229)  # Indigo
accent_color = (34, 211, 238)  # Cyan

for size in sizes:
    # Create image
    img = Image.new('RGB', (size, size), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Draw circle
    margin = size // 8
    draw.ellipse([margin, margin, size - margin, size - margin], 
                 fill=None, outline=accent_color, width=max(2, size // 40))
    
    # Draw crosshair
    center = size // 2
    line_width = max(2, size // 40)
    line_length = size // 3
    
    # Horizontal line
    draw.line([center - line_length, center, center + line_length, center], 
              fill=accent_color, width=line_width)
    
    # Vertical line
    draw.line([center, center - line_length, center, center + line_length], 
              fill=accent_color, width=line_width)
    
    # Save icon
    filename = f'{icons_dir}/icon-{size}x{size}.png'
    img.save(filename, 'PNG')
    print(f'Created {filename}')

print('\nAll icons generated successfully!')
print('Your app is now ready to be installed as a PWA!')
