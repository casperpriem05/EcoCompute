import json
from typing import Dict

def calculate_environmental_impact(query_statistics: Dict[str, int]) -> Dict[str, float]:
    """
    Calculate total energy consumption and water usage based on query statistics.
    
    Uses the following constants from the research notes:
    - Energy per query: 0.34 Wh (from Sam Altman/Microsoft research)
    - Microsoft PUE: 1.16 (Power Usage Effectiveness)
    - Microsoft WUE: 0.30 L/kWh (Water Usage Effectiveness)
    
    Args:
        query_statistics (Dict): Results from calculate_queries function containing:
            - total_queries: Total number of queries
            - total_tokens_in: Total input tokens
            - total_tokens_out: Total output tokens
    
    Returns:
        Dict containing environmental impact calculations
    """
    
    ENERGY_PER_QUERY_WH = 0.34  # Watt-hours per query
    PUE = 1.16  # Power Usage Effectiveness (Microsoft global average)
    WUE = 0.30  # Water Usage Effectiveness in L/kWh (Microsoft global average)
    
    total_queries = query_statistics['total_queries']
    
    # Calculate total energy consumption
    total_energy_wh = total_queries * ENERGY_PER_QUERY_WH
    total_energy_kwh = total_energy_wh / 1000  # Convert Wh to kWh
    
    # Calculate IT equipment energy (excluding cooling overhead)
    it_energy_wh = total_energy_wh / PUE
    it_energy_kwh = it_energy_wh / 1000  # Convert Wh to kWh
    
    # Calculate water usage
    water_usage_liters = it_energy_kwh * WUE
    water_usage_ml = water_usage_liters * 1000  # Convert L to mL
    
    # Calculate per-query averages
    energy_per_query_wh = ENERGY_PER_QUERY_WH
    energy_per_query_kwh = ENERGY_PER_QUERY_WH / 1000
    it_energy_per_query_wh = ENERGY_PER_QUERY_WH / PUE
    it_energy_per_query_kwh = it_energy_per_query_wh / 1000
    water_per_query_l = it_energy_per_query_kwh * WUE
    water_per_query_ml = water_per_query_l * 1000
    
    results = {
        # Total consumption
        'total_queries': total_queries,
        'total_energy_wh': total_energy_wh,
        'total_energy_kwh': total_energy_kwh,
        'total_it_energy_wh': it_energy_wh,
        'total_it_energy_kwh': it_energy_kwh,
        'total_water_liters': water_usage_liters,
        'total_water_ml': water_usage_ml,
        
        # Per-query consumption
        'energy_per_query_wh': energy_per_query_wh,
        'energy_per_query_kwh': energy_per_query_kwh,
        'it_energy_per_query_wh': it_energy_per_query_wh,
        'it_energy_per_query_kwh': it_energy_per_query_kwh,
        'water_per_query_l': water_per_query_l,
        'water_per_query_ml': water_per_query_ml,
        
        # Efficiency metrics used
        'pue': PUE,
        'wue_l_per_kwh': WUE
    }
    
    return results

def print_environmental_impact(results: Dict[str, float]) -> None:
    """
    Print formatted environmental impact calculations.
    
    Args:
        results (Dict): Results from calculate_environmental_impact function
    """
    print("\n" + "="*60)
    print("ENVIRONMENTAL IMPACT CALCULATIONS")
    print("="*60)
    
    print(f"Total Queries Analyzed: {results['total_queries']:,}")
    print(f"Efficiency Metrics Used:")
    print(f"  - PUE (Power Usage Effectiveness): {results['pue']}")
    print(f"  - WUE (Water Usage Effectiveness): {results['wue_l_per_kwh']} L/kWh")
    
    print(f"\nPER-QUERY CONSUMPTION:")
    print(f"  - Total Energy: {results['energy_per_query_wh']:.3f} Wh ({results['energy_per_query_kwh']:.6f} kWh)")
    print(f"  - IT Equipment Energy: {results['it_energy_per_query_wh']:.3f} Wh ({results['it_energy_per_query_kwh']:.6f} kWh)")
    print(f"  - Water Usage: {results['water_per_query_ml']:.3f} mL ({results['water_per_query_l']:.6f} L)")
    
    print(f"\nTOTAL CONSUMPTION:")
    print(f"  - Total Energy: {results['total_energy_wh']:,.1f} Wh ({results['total_energy_kwh']:,.3f} kWh)")
    print(f"  - IT Equipment Energy: {results['total_it_energy_wh']:,.1f} Wh ({results['total_it_energy_kwh']:,.3f} kWh)")
    print(f"  - Water Usage: {results['total_water_ml']:,.1f} mL ({results['total_water_liters']:,.3f} L)")
    
    print(f"\nSCALE COMPARISON:")
    print(f"  - Water usage equivalent to: {results['total_water_ml']:.1f} mL")
    if results['total_water_ml'] >= 1000:
        print(f"  - Or: {results['total_water_liters']:.3f} liters")
    
    # Additional context
    print(f"\nCALCULATION METHOD:")
    print(f"  1. Total Energy = {results['total_queries']:,} queries × 0.34 Wh/query = {results['total_energy_wh']:,.1f} Wh")
    print(f"  2. IT Energy = Total Energy ÷ PUE = {results['total_energy_wh']:,.1f} Wh ÷ {results['pue']} = {results['total_it_energy_wh']:,.1f} Wh")
    print(f"  3. Water Usage = IT Energy × WUE = {results['total_it_energy_kwh']:,.3f} kWh × {results['wue_l_per_kwh']} L/kWh = {results['total_water_liters']:,.3f} L")

def load_query_statistics_from_file(filename: str = "query_statistics.json") -> Dict[str, int]:
    """
    Load query statistics from a JSON file (if it exists).
    For demonstration purposes - you can also pass the results directly.
    
    Args:
        filename (str): Path to the query statistics JSON file
        
    Returns:
        Dict containing query statistics
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File {filename} not found. Please run calculate_queries.py first or provide statistics manually.")
        return None

def calculate_from_queries_function(json_file_path: str = "conversations.json") -> None:
    """
    Calculate environmental impact directly from conversations.json file.
    This combines the query calculation and environmental impact analysis.
    
    Args:
        json_file_path (str): Path to the conversations.json file
    """
    try:
        # Import the calculate_queries function
        from calculate_queries import calculate_queries
        
        print("Calculating query statistics...")
        query_stats = calculate_queries(json_file_path)
        
        print("\nCalculating environmental impact...")
        impact_results = calculate_environmental_impact(query_stats)
        
        # Print both query statistics and environmental impact
        from calculate_queries import print_query_statistics
        print_query_statistics(query_stats)
        print_environmental_impact(impact_results)
        
    except ImportError:
        print("Error: calculate_queries.py not found. Please ensure it's in the same directory.")
    except Exception as e:
        print(f"Error: {e}")

def main():
    """
    Main function to calculate environmental impact.
    """
    print("Environmental Impact Calculator")
    print("="*40)
    print("Options:")
    print("1. Calculate from conversations.json file")
    print("2. Enter statistics manually")
    
    choice = input("\nChoose option (1 or 2): ").strip()
    
    if choice == "1":
        calculate_from_queries_function()
    elif choice == "2":
        # Manual input for demonstration
        print("\nEnter query statistics manually:")
        total_queries = int(input("Total queries: "))
        total_tokens_in = int(input("Total tokens in (optional, can be 0): ") or "0")
        total_tokens_out = int(input("Total tokens out (optional, can be 0): ") or "0")
        
        query_stats = {
            'total_queries': total_queries,
            'total_tokens_in': total_tokens_in,
            'total_tokens_out': total_tokens_out
        }
        
        # Calculate environmental impact
        impact_results = calculate_environmental_impact(query_stats)
        
        # Print results
        print_environmental_impact(impact_results)
    else:
        print("Invalid choice. Please run again and choose 1 or 2.")

if __name__ == "__main__":
    main()
