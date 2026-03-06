import copy

# Sample data (extend for full day if needed)
demands = {
    6: {'A': 20, 'B': 15, 'C': 25},
    7: {'A': 22, 'B': 16, 'C': 28},
    # Add more hours...
}

sources = {
    'S1': {'type': 'Solar', 'cap': 50, 'hours': range(6,19), 'cost': 1.0},
    'S2': {'type': 'Hydro', 'cap': 40, 'hours': range(0,25), 'cost': 1.5},
    'S3': {'type': 'Diesel', 'cap': 60, 'hours': range(17,24), 'cost': 3.0},
}

def allocate_hour(hour, districts):
    avail_sources = sorted([s for s in sources if hour in sources[s]['hours']], key=lambda s: sources[s]['cost'])
    allocation = {d: {'Solar': 0, 'Hydro': 0, 'Diesel': 0, 'Total': 0} for d in districts}
    remaining_cap = {s: sources[s]['cap'] for s in avail_sources}
    
    for district in ['A', 'B', 'C']:  # Order by demand size? Arbitrary
        demand = districts[district]
        min_d = demand * 0.9
        max_d = demand * 1.1
        
        assigned = 0
        for s in avail_sources:
            if assigned >= max_d:
                break
            can_assign = min(remaining_cap[s], max_d - assigned)
            if can_assign > 0:
                allocation[district][sources[s]['type']] += can_assign
                assigned += can_assign
                remaining_cap[s] -= can_assign
        
        allocation[district]['Total'] = assigned
        if assigned < min_d:
            print(f"Warning: {district} at {hour} underfulfilled: {assigned}/{demand}")
    
    return allocation, remaining_cap

# Run for sample
for hour in [6, 7]:
    alloc, _ = allocate_hour(hour, demands[hour])
    print(f"Hour {hour}:")
    for d in alloc:
        print(f"  {d}: {alloc[d]}")
    
    # Cost calculation
    total_cost = 0
    renewable = 0
    total_used = sum(alloc[d]['Total'] for d in alloc)
    for d in alloc:
        total_cost += alloc[d]['Solar'] * 1.0 + alloc[d]['Hydro'] * 1.5 + alloc[d]['Diesel'] * 3.0
        renewable += alloc[d]['Solar'] + alloc[d]['Hydro']
    print(f"Total Cost: Rs. {total_cost}")
    print(f"% Renewable: {renewable / total_used * 100 if total_used else 0}%")
    # Diesel use: Check if >0 for hours/districts

# Efficiency: Greedy is O(h * d * s), fast. Trade-off: May not always optimal if source constraints tight, but with greedy by cost, minimizes well.