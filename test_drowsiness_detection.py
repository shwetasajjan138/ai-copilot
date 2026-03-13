"""
Real-time AI Driver Drowsiness Detection System - ENHANCED
Monitors eyes, blinking, yawning, and head movement
Triggers voice alerts and siren warnings
Displays comprehensive driver status panel
"""

import cv2
import sys
import os
import time

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.driver_monitoring import DriverMonitor
from modules.drowsiness_alert import DrowsinessAlertSystem

def main():
    print("=" * 70)
    print("AI DRIVER DROWSINESS DETECTION SYSTEM - ENHANCED")
    print("=" * 70)
    print("\nFeatures:")
    print("✓ Real-time eye closure detection with EAR smoothing")
    print("✓ Blink frequency monitoring (normal: 10-25/min)")
    print("✓ Yawn detection with MAR smoothing")
    print("✓ Head movement tracking (left, right, up, down)")
    print("✓ History-based drowsiness scoring")
    print("✓ Voice alerts for drowsiness")
    print("✓ Loud siren for severe drowsiness")
    print("✓ Comprehensive driver status display")
    print("\nAlert Levels:")
    print("  MILD     - Voice: 'Stay alert and drive safely'")
    print("  MODERATE - Voice: 'Consider taking a break soon'")
    print("  SEVERE   - SIREN: 'PULL OVER IMMEDIATELY!'")
    print("\nDriver Status Panel:")
    print("  • Alertness Score (0-100%)")
    print("  • Eye Status (OPEN/CLOSED) with EAR")
    print("  • Yawn Status (YES/NO) with MAR")
    print("  • Blink Frequency (blinks/min)")
    print("  • Head Direction (FORWARD/LEFT/RIGHT/UP/DOWN)")
    print("  • Alert Level (ALERT/MILD/MODERATE/SEVERE)")
    print("\nPress 'q' to quit")
    print("=" * 70)
    
    # Initialize system
    monitor = DriverMonitor()
    alert_system = monitor.alert_system
    
    # Open webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("\n❌ ERROR: Could not open webcam")
        print("Running in simulation mode...")
        cap = None
    else:
        print("\n✓ Webcam initialized successfully")
        # Set camera properties for better quality
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        cap.set(cv2.CAP_PROP_FPS, 30)
    
    print("\nStarting detection...\n")
    
    frame_count = 0
    start_time = time.time()
    fps = 0
    
    try:
        while True:
            # Get frame
            if cap:
                ret, frame = cap.read()
                if not ret:
                    print("Failed to read frame")
                    break
            else:
                # Simulation mode
                frame = None
            
            # Detect fatigue
            fatigue_data = monitor.detect_fatigue(frame)
            
            # Calculate FPS
            frame_count += 1
            if frame_count % 30 == 0:
                elapsed = time.time() - start_time
                fps = 30 / elapsed if elapsed > 0 else 0
                start_time = time.time()
            
            # Display status every 30 frames
            if frame_count % 30 == 0:
                alert_level = fatigue_data.get('alert_info', {}).get('level', 0)
                level_names = ["ALERT", "MILD", "MODERATE", "SEVERE"]
                print(f"\r[Frame {frame_count}] FPS: {fps:.1f} | "
                      f"Alertness: {fatigue_data['alertness_score']:.1f}% | "
                      f"Eyes: {'CLOSED' if fatigue_data['eyes_closed'] else 'Open'} | "
                      f"EAR: {fatigue_data.get('ear', 0):.3f} | "
                      f"Yawn: {'YES' if fatigue_data['yawn_detected'] else 'No'} | "
                      f"MAR: {fatigue_data.get('mar', 0):.3f} | "
                      f"Blinks: {int(fatigue_data.get('blink_frequency', 0))}/min | "
                      f"Head: {fatigue_data['head_direction']} | "
                      f"Level: {level_names[alert_level]}", 
                      end='')
            
            # Draw overlays
            if frame is not None and 'alert_info' in fatigue_data:
                # Draw alert overlay
                frame = alert_system.draw_alert_overlay(frame, fatigue_data['alert_info'])
                # Draw driver status panel
                frame = alert_system.draw_driver_status(frame, fatigue_data, fatigue_data['alert_info'])
                
                # Add FPS counter
                cv2.putText(frame, f"FPS: {fps:.1f}", 
                           (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                
                # Show frame
                cv2.imshow('Drowsiness Detection - Enhanced', frame)
            
            # Check for quit
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("\n\nStopping detection...")
                break
    
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    
    finally:
        # Cleanup
        if cap:
            cap.release()
        cv2.destroyAllWindows()
        print("\n✓ System shutdown complete")
        print("=" * 70)
        print(f"\nSession Summary:")
        print(f"  Total Frames Processed: {frame_count}")
        print(f"  Average FPS: {fps:.1f}")
        print("\nThank you for using the AI Drowsiness Detection System!")
        print("Drive safe! 🚗")
        print("=" * 70)

if __name__ == "__main__":
    main()
