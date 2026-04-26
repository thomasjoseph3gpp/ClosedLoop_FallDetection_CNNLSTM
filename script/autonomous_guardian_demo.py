"""
Autonomous Guardian: Closed-Loop Fall Detection and Response
Inference Demo - Patent Pending | Paper Under Review at IEEE Sensors Journal

This code demonstrates the core inference logic of the proposed system.
Training code and model weights are not included to protect intellectual property.
"""

import numpy as np
import time
from datetime import datetime

class AutonomousGuardianInference:
    """
    Demonstration of the closed-loop policy decision module.
    For full system implementation with trained models, please contact the author.
    """
    
    def __init__(self):
        self.threshold = 0.5
        self.max_loops = 5
        
    def simulate_model_a_prediction(self, sensor_window):
        """
        Placeholder for Model A (Binary Fall Detection).
        In full implementation, this would be a trained CNN-LSTM model.
        For demo, returns probability based on synthetic logic.
        """
        # Simulate fall detection based on impact level
        impact = np.max(np.abs(sensor_window[-30:]))
        if impact > 2.5:
            return 0.95
        elif impact > 1.5:
            return 0.65
        else:
            return 0.15
    
    def simulate_model_b_prediction(self, sensor_window):
        """
        Placeholder for Model B (17-Class Classification).
        Returns fall type (10-17) or ADL (1-9).
        """
        impact = np.max(np.abs(sensor_window[-30:]))
        if impact > 2.5:
            return 13  # Fall backward (example)
        else:
            return 4   # Walking (example)
    
    def compute_impact(self, sensor_window):
        """Compute impact magnitude from sensor data."""
        return np.max(np.abs(sensor_window))
    
    def compute_stillness(self, sensor_window):
        """Compute stillness after impact."""
        abs_data = np.abs(sensor_window)
        impact_idx = np.argmax(abs_data) // 3
        post_impact = sensor_window[impact_idx:]
        return np.std(post_impact, axis=0).mean()
    
    def agent_policy(self, prob_fall, impact, stillness, action_history, uncertainty_history):
        """
        Sequential rule-based policy decision module.
        Rules are evaluated in order; first satisfied condition selects action.
        """
        # Rule 1: Too many waits -> escalate fast
        if action_history.count("wait_and_monitor") >= 2:
            return "escalate_fast"
        
        # Rule 2: Increasing uncertainty -> escalate fast
        if len(uncertainty_history) > 1:
            if uncertainty_history[-1] > uncertainty_history[-2]:
                return "escalate_fast"
        
        # Rule 3: Low confidence -> no fall
        if prob_fall < 0.5:
            return "no_fall"
        
        # Rule 4: High confidence or high impact -> immediate alert
        if prob_fall >= 0.7 or impact > 2.5:
            return "immediate_alert"
        
        # Rule 5: Stillness detected -> confirm and alert
        if stillness < 0.1:
            return "confirm_and_alert"
        
        # Rule 6: Uncertain -> collect more data
        if prob_fall < 0.7:
            return "collect_more_data"
        
        # Default: wait and monitor
        return "wait_and_monitor"
    
    def run_demo(self, sensor_window):
        """
        Run closed-loop inference demo on a sensor window.
        """
        print("\n" + "=" * 60)
        print("AUTONOMOUS GUARDIAN - INFERENCE DEMO")
        print("=" * 60)
        
        # Initial prediction
        prob_fall = self.simulate_model_a_prediction(sensor_window)
        
        if prob_fall < self.threshold:
            print("No fall detected.")
            return {"action": "no_fall", "confidence": prob_fall}
        
        print(f"Fall detected with {prob_fall:.1%} confidence")
        
        # Get fall type
        fall_type = self.simulate_model_b_prediction(sensor_window)
        print(f"Fall classification: Type {fall_type}")
        
        # Compute features
        impact = self.compute_impact(sensor_window)
        stillness = self.compute_stillness(sensor_window)
        
        print(f"Impact: {impact:.2f}g | Stillness: {stillness:.4f}")
        
        # Initialize memory
        action_history = []
        uncertainty_history = []
        loop_count = 0
        
        while loop_count < self.max_loops:
            
            uncertainty = 1 - prob_fall
            action = self.agent_policy(prob_fall, impact, stillness, 
                                       action_history, uncertainty_history)
            
            action_history.append(action)
            uncertainty_history.append(uncertainty)
            loop_count += 1
            
            print(f"Loop {loop_count}: Confidence={prob_fall:.1%}, Action={action}")
            
            if action == "no_fall":
                print("No fall confirmed.")
                break
            elif action == "immediate_alert":
                print("ALERT: Immediate alert triggered!")
                self.send_alert(fall_type, prob_fall, action)
                break
            elif action == "confirm_and_alert":
                print("ALERT: Confirmation and alert triggered!")
                self.send_alert(fall_type, prob_fall, action)
                break
            elif action == "escalate_fast":
                print("ESCALATION: Fast escalation triggered!")
                self.escalate()
                break
            elif action == "collect_more_data":
                print("Collecting more data... (simulated)")
                prob_fall = min(prob_fall + 0.1, 1.0)
                continue
            elif action == "wait_and_monitor":
                print("Waiting 2 seconds...")
                time.sleep(2)
                prob_fall = max(prob_fall - 0.05, 0.0)
                continue
        
        return {
            "action": action,
            "confidence": prob_fall,
            "fall_type": fall_type,
            "loops": loop_count,
            "action_history": action_history
        }
    
    def send_alert(self, fall_type, confidence, action):
        """Simulate alert dispatch."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[ALERT SENT] Time: {timestamp}, Fall Type: {fall_type}, "
              f"Confidence: {confidence:.1%}, Action: {action}")
    
    def escalate(self):
        """Simulate escalation to emergency services."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[911 ESCALATION] Called at {timestamp}")


# ============================================================================
# DEMO
# ============================================================================

if __name__ == "__main__":
    
    # Generate synthetic sensor data (151 timesteps, 3 axes)
    # In production, this would come from real accelerometer
    np.random.seed(42)
    
    # Simulate a fall event (high impact followed by stillness)
    synthetic_fall = np.random.normal(0, 0.3, (151, 3))
    synthetic_fall[100:120, :] = 4.0  # Impact spike
    synthetic_fall[120:, :] = 0.05    # Stillness after fall
    
    # Run demo
    guardian = AutonomousGuardianInference()
    result = guardian.run_demo(synthetic_fall)
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETE")
    print("=" * 60)
    print(f"Final Action: {result['action']}")
    print(f"Loops executed: {result['loops']}")
    print(f"Action trace: {result['action_history']}")
    print("\nNote: This is a demonstration. Full implementation requires trained models.")
    print("For licensing and collaboration: thomasjoseph3gpp@gmail.com")
