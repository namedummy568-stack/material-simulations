def parse_simulation_data(filepath):
    with open(filepath, 'r') as f:
        data = f.read()
    # Simulate a bug: Fails for large datasets
    if len(data) > 1024 * 1024:  # If data size > 1MB
        raise ValueError("Dataset too large for current parser.")
    return data