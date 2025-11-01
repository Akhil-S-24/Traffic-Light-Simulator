# ========================
# TRAFFIC LIGHT SIMULATOR
# ========================

import time
import os

class TrafficLightSimulator:
    def __init__(self):
        # Traffic light states
        self.light_states = {
            'north_south': 'RED',
            'east_west': 'RED',
            'pedestrian_ns': 'DONT_WALK',
            'pedestrian_ew': 'DONT_WALK'
        }
        
        # Timing configurations (in seconds)
        self.timing = {
            'GREEN': 10,
            'YELLOW': 3,
            'RED': 13,
            'WALK': 7,
            'FLASHING_DONT_WALK': 5
        }
        
        # System variables
        self.emergency_mode = False
        self.manual_override = False
        self.system_active = True
        
    # ===== 1. CORE TRAFFIC LIGHT LOGIC =====
    def change_lights(self):
        print("\n" + "="*50)
        print("        TRAFFIC LIGHT CYCLE STARTING")
        print("="*50)
        
        while self.system_active:
            # Check for emergency vehicle first
            if self.check_emergency_vehicle():
                self.activate_emergency_mode()
                continue
            
            # Normal traffic light cycle
            print(f"\n🚦 CYCLE {int(time.time()) % 10000}: Normal Operation")
            
            # Phase 1: North-South Green, East-West Red
            self.light_states['north_south'] = 'GREEN'
            self.light_states['east_west'] = 'RED'
            self.light_states['pedestrian_ns'] = 'WALK'
            self.light_states['pedestrian_ew'] = 'DONT_WALK'
            
            self.display_status()
            print("📍 Phase 1: North-South MOVING | East-West STOPPED")
            print("🚶 Pedestrians: North-South CAN CROSS | East-West WAIT")
            self.countdown_timer(self.timing['GREEN'])
            
            # Phase 2: North-South Yellow, East-West Red
            self.light_states['north_south'] = 'YELLOW'
            self.light_states['pedestrian_ns'] = 'FLASHING_DONT_WALK'
            
            self.display_status()
            print("📍 Phase 2: North-South PREPARE TO STOP | East-West STOPPED")
            print("🚶 Pedestrians: North-South FINISH CROSSING")
            self.countdown_timer(self.timing['YELLOW'])
            
            # Phase 3: All Red (safety interval)
            self.light_states['north_south'] = 'RED'
            self.light_states['pedestrian_ns'] = 'DONT_WALK'
            
            self.display_status()
            print("📍 Phase 3: ALL DIRECTIONS STOPPED - Safety Interval")
            self.countdown_timer(2)
            
            # Phase 4: East-West Green, North-South Red
            self.light_states['east_west'] = 'GREEN'
            self.light_states['pedestrian_ew'] = 'WALK'
            
            self.display_status()
            print("📍 Phase 4: East-West MOVING | North-South STOPPED")
            print("🚶 Pedestrians: East-West CAN CROSS | North-South WAIT")
            self.countdown_timer(self.timing['GREEN'])
            
            # Phase 5: East-West Yellow, North-South Red
            self.light_states['east_west'] = 'YELLOW'
            self.light_states['pedestrian_ew'] = 'FLASHING_DONT_WALK'
            
            self.display_status()
            print("📍 Phase 5: East-West PREPARE TO STOP | North-South STOPPED")
            print("🚶 Pedestrians: East-West FINISH CROSSING")
            self.countdown_timer(self.timing['YELLOW'])
            
            # Phase 6: All Red (safety interval)
            self.light_states['east_west'] = 'RED'
            self.light_states['pedestrian_ew'] = 'DONT_WALK'
            
            self.display_status()
            print("📍 Phase 6: ALL DIRECTIONS STOPPED - Safety Interval")
            self.countdown_timer(2)
    
    # ===== 2. EMERGENCY VEHICLE HANDLING =====
    def check_emergency_vehicle(self):
        # Simulate random emergency vehicle detection (1 in 10 cycles)
        import random
        return random.randint(1, 10) == 1
    
    def activate_emergency_mode(self):
        print("\n🚨 🚨 🚨 EMERGENCY VEHICLE DETECTED! 🚨 🚨 🚨")
        print("🟢 All lights turning GREEN for emergency passage!")
        
        # Store current states
        previous_states = self.light_states.copy()
        
        # Set all lights to green for emergency vehicle
        self.light_states['north_south'] = 'GREEN'
        self.light_states['east_west'] = 'GREEN'
        self.light_states['pedestrian_ns'] = 'DONT_WALK'
        self.light_states['pedestrian_ew'] = 'DONT_WALK'
        
        self.display_status()
        self.countdown_timer(8)  # Emergency clearance time
        
        print("✅ Emergency vehicle has passed. Resuming normal operation...")
        
        # Restore previous states
        self.light_states = previous_states
        self.emergency_mode = False
    
    # ===== 3. PEDESTRIAN CROSSING CONTROL =====
    def pedestrian_button_pressed(self, direction):
        print(f"\n🚶 Pedestrian button pressed for {direction} crossing!")
        
        current_main_light = self.light_states['north_south' if direction in ['north', 'south'] else 'east_west']
        pedestrian_light = self.light_states[f'pedestrian_{"ns" if direction in ["north", "south"] else "ew"}']
        
        if current_main_light == 'GREEN':
            print("⏳ Please wait for next pedestrian cycle...")
            # Will automatically handle in next cycle
        elif current_main_light == 'RED' and pedestrian_light == 'DONT_WALK':
            print("✅ Request acknowledged. Walk signal will activate soon.")
            # Logic to prioritize pedestrian in next cycle
        else:
            print("🚦 Pedestrian signal already active or changing.")
    
    # ===== 4. MANUAL OVERRIDE SYSTEM =====
    def manual_control(self):
        print("\n🎮 MANUAL CONTROL MODE ACTIVATED")
        self.manual_override = True
        
        while self.manual_override:
            print("\n" + "="*40)
            print("        MANUAL CONTROL PANEL")
            print("="*40)
            print("1. Set North-South GREEN")
            print("2. Set East-West GREEN")
            print("3. Set All RED")
            print("4. Activate Pedestrian Crossing")
            print("5. Return to Automatic Mode")
            
            choice = input("Enter choice (1-5): ")
            
            if choice == "1":
                self.light_states['north_south'] = 'GREEN'
                self.light_states['east_west'] = 'RED'
                self.light_states['pedestrian_ns'] = 'WALK'
                self.light_states['pedestrian_ew'] = 'DONT_WALK'
                print("🟢 North-South: GREEN | East-West: RED")
                
            elif choice == "2":
                self.light_states['north_south'] = 'RED'
                self.light_states['east_west'] = 'GREEN'
                self.light_states['pedestrian_ns'] = 'DONT_WALK'
                self.light_states['pedestrian_ew'] = 'WALK'
                print("🟢 East-West: GREEN | North-South: RED")
                
            elif choice == "3":
                self.light_states['north_south'] = 'RED'
                self.light_states['east_west'] = 'RED'
                self.light_states['pedestrian_ns'] = 'DONT_WALK'
                self.light_states['pedestrian_ew'] = 'DONT_WALK'
                print("🔴 ALL DIRECTIONS: RED")
                
            elif choice == "4":
                direction = input("Enter direction (north-south/east-west): ").lower()
                if direction in ['north', 'south', 'north-south']:
                    self.light_states['pedestrian_ns'] = 'WALK'
                    print("🚶 North-South Pedestrian: WALK")
                else:
                    self.light_states['pedestrian_ew'] = 'WALK'
                    print("🚶 East-West Pedestrian: WALK")
                    
            elif choice == "5":
                self.manual_override = False
                print("🔄 Returning to automatic mode...")
                break
                
            else:
                print("❌ Invalid choice!")
            
            self.display_status()
            input("Press Enter to continue...")
    
    # ===== 5. TIMING AND UTILITY FUNCTIONS =====
    def countdown_timer(self, seconds):
        for i in range(seconds, 0, -1):
            if self.emergency_mode:
                break
            print(f"⏰ {i} seconds remaining...", end='\r')
            time.sleep(1)
        print(" " * 30, end='\r')  # Clear line
    
    def display_status(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n" + "="*60)
        print("                TRAFFIC LIGHT STATUS")
        print("="*60)
        
        # North-South Road
        ns_color = "🟢" if self.light_states['north_south'] == 'GREEN' else "🟡" if self.light_states['north_south'] == 'YELLOW' else "🔴"
        ns_ped = "🚶 WALK" if self.light_states['pedestrian_ns'] == 'WALK' else "✋ FLASHING" if self.light_states['pedestrian_ns'] == 'FLASHING_DONT_WALK' else "🚫 DONT WALK"
        
        # East-West Road
        ew_color = "🟢" if self.light_states['east_west'] == 'GREEN' else "🟡" if self.light_states['east_west'] == 'YELLOW' else "🔴"
        ew_ped = "🚶 WALK" if self.light_states['pedestrian_ew'] == 'WALK' else "✋ FLASHING" if self.light_states['pedestrian_ew'] == 'FLASHING_DONT_WALK' else "🚫 DONT WALK"
        
        print(f"\n           NORTH")
        print(f"             |")
        print(f"WEST -- {ns_color} {self.light_states['north_south']:6} {ew_color} {self.light_states['east_west']:6} -- EAST")
        print(f"             |")
        print(f"           SOUTH")
        
        print(f"\n🚶 PEDESTRIAN SIGNALS:")
        print(f"   North-South: {ns_ped}")
        print(f"   East-West:   {ew_ped}")
        
        if self.emergency_mode:
            print("\n🚨 EMERGENCY MODE ACTIVE")
        if self.manual_override:
            print("\n🎮 MANUAL CONTROL ACTIVE")
    
    # ===== 6. MAIN MENU AND CONTROL =====
    def main_menu(self):
        print("🚦 WELCOME TO TRAFFIC LIGHT SIMULATOR")
        
        while True:
            print("\n" + "="*50)
            print("            MAIN CONTROL PANEL")
            print("="*50)
            print("1. Start Automatic Traffic Light Cycle")
            print("2. Manual Control Mode")
            print("3. Simulate Pedestrian Button Press")
            print("4. Adjust Timing Settings")
            print("5. System Status")
            print("6. Exit")
            print("-" * 50)
            
            choice = input("Enter your choice (1-6): ")
            
            if choice == "1":
                self.system_active = True
                try:
                    self.change_lights()
                except KeyboardInterrupt:
                    print("\n⏹️  Simulation stopped by user")
                    self.system_active = False
                    
            elif choice == "2":
                self.manual_control()
                
            elif choice == "3":
                direction = input("Enter direction (north-south/east-west): ").lower()
                self.pedestrian_button_pressed(direction)
                input("Press Enter to continue...")
                
            elif choice == "4":
                self.adjust_timing()
                
            elif choice == "5":
                self.display_status()
                input("Press Enter to continue...")
                
            elif choice == "6":
                print("👋 Thank you for using Traffic Light Simulator!")
                break
                
            else:
                print("❌ Invalid choice! Please enter 1-6")
    
    def adjust_timing(self):
        print("\n⏰ TIMING CONFIGURATION")
        print("Current timings:")
        for key, value in self.timing.items():
            print(f"  {key}: {value} seconds")
        
        try:
            new_green = int(input("Enter new GREEN light duration (seconds): ") or self.timing['GREEN'])
            new_yellow = int(input("Enter new YELLOW light duration (seconds): ") or self.timing['YELLOW'])
            
            if new_green > 0 and new_yellow > 0:
                self.timing['GREEN'] = new_green
                self.timing['YELLOW'] = new_yellow
                self.timing['RED'] = new_green + new_yellow + 2  # Auto-calculate red time
                print("✅ Timing updated successfully!")
            else:
                print("❌ Timing must be positive numbers!")
                
        except ValueError:
            print("❌ Please enter valid numbers!")

# ===== RUN THE SIMULATOR =====
if __name__ == "__main__":
    simulator = TrafficLightSimulator()
    simulator.main_menu()