def parse_simulation_data(filepath):
    # Simulate a fix: Handle large datasets by processing in chunks
    with open(filepath, 'r') as f:
        chunks = []
        while True:
            chunk = f.read(1024 * 1024)  # Read in 1MB chunks
            if not chunk:
                break
            chunks.append(chunk)
    return "".join(chunks)