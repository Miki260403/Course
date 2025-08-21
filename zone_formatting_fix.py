# Fix for the zone formatting error in mt5_ema_bot.py line 1834
# 
# The error occurs because 'zone' is a dictionary, not a numeric value
# Here are the potential fixes depending on your zone data structure:

# Option 1: If zones are dictionaries with a 'price' or 'level' key
def fix_option_1(demand_zones):
    """If zones are dicts like {'price': 1234.56, 'strength': 0.8, ...}"""
    recent_demand = [f"{zone['price']:.2f}" for zone in demand_zones[-3:]]
    return recent_demand

# Option 2: If zones are dictionaries with a 'high' and 'low' key (use average)
def fix_option_2(demand_zones):
    """If zones are dicts like {'high': 1235.0, 'low': 1230.0, ...}"""
    recent_demand = [f"{(zone['high'] + zone['low']) / 2:.2f}" for zone in demand_zones[-3:]]
    return recent_demand

# Option 3: If zones are dictionaries with a 'level' key
def fix_option_3(demand_zones):
    """If zones are dicts like {'level': 1234.56, 'type': 'demand', ...}"""
    recent_demand = [f"{zone['level']:.2f}" for zone in demand_zones[-3:]]
    return recent_demand

# Option 4: If you want to display multiple values from the zone dict
def fix_option_4(demand_zones):
    """If you want to show multiple zone properties"""
    recent_demand = [f"Price: {zone.get('price', 0):.2f}, Strength: {zone.get('strength', 0):.2f}" 
                    for zone in demand_zones[-3:]]
    return recent_demand

# Option 5: Safe version that handles both numeric and dict zones
def fix_option_5(demand_zones):
    """Safe version that works with both numeric values and dictionaries"""
    recent_demand = []
    for zone in demand_zones[-3:]:
        if isinstance(zone, dict):
            # Try common keys for price/level
            price = zone.get('price') or zone.get('level') or zone.get('high') or 0
            recent_demand.append(f"{price:.2f}")
        else:
            # Assume it's a numeric value
            recent_demand.append(f"{zone:.2f}")
    return recent_demand

# Example usage and testing
if __name__ == "__main__":
    # Test with dictionary zones
    test_demand_zones = [
        {'price': 1234.56, 'strength': 0.8},
        {'price': 1235.67, 'strength': 0.9},
        {'price': 1236.78, 'strength': 0.7},
        {'price': 1237.89, 'strength': 0.6},
        {'price': 1238.90, 'strength': 0.5}
    ]
    
    print("Original error would occur with:")
    print("recent_demand = [f\"{zone:.2f}\" for zone in demand_zones[-3:]]")
    print()
    
    print("Fix Option 1 result:", fix_option_1(test_demand_zones))
    print("Fix Option 5 result:", fix_option_5(test_demand_zones))