import gc
import tracemalloc

# Function to create some objects
def create_objects():
    objects = []
    for i in range(1000):
        obj = []
        obj.append(obj)
        objects.append(obj)
    return objects

# Function to display memory usage
def display_memory():
    current, peak = tracemalloc.get_traced_memory()
    print("Current Memory Usage:", current, "bytes")
    print("Peak Memory Usage:", peak, "bytes")

# Start tracing memory
tracemalloc.start()

# Display initial memory usage
print("Initial Memory Usage:")
display_memory()

# Create objects and display memory usage
objects = create_objects()
del objects

print("\nMemory Usage Before Garbage Collection:")
display_memory()

# Enable garbage collection debugging
gc.set_debug(gc.DEBUG_STATS)

# Collect garbage
collected = gc.collect()

print("\nGarbage Collected:", collected, "objects")

# Display memory usage after collection
print("\nMemory Usage After Garbage Collection:")
display_memory()

# Disable garbage collection debugging
gc.set_debug(0)

# Stop memory tracing
tracemalloc.stop()

print("\nGarbage Collection Completed!")